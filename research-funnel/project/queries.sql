-- stage_counts
SELECT stage,outcome,count(*) AS n FROM stage_events GROUP BY stage,outcome ORDER BY stage,outcome;
-- reasons_by_sector
SELECT sector,outcome,reason,count(*) AS n FROM decisions JOIN issuers ON issuer=id GROUP BY sector,outcome,reason ORDER BY sector,outcome,reason;
-- missing
SELECT metric,count(*) AS missing_slots FROM gaps GROUP BY metric ORDER BY missing_slots DESC,metric;
-- wipro_trace
SELECT r.rule,r.status,r.value,r.unit,f.fact_id,f.raw,f.unit AS original_unit,f.locator,d.id AS source,d.available,d.url FROM rule_results r JOIN evidence e USING(issuer,rule) JOIN facts f USING(fact_id) JOIN documents d ON d.id=f.source WHERE r.issuer='WIPRO' ORDER BY rule,f.fact_id;
-- excluded_at_cutoff
SELECT f.fact_id,d.available,f.state FROM facts f JOIN documents d ON f.source=d.id CROSS JOIN evaluation_runs a WHERE d.available='' OR d.available>substr(a.cutoff,1,10) OR f.state='unverified';
-- outcome_counts
SELECT outcome,count(*) AS n FROM decisions GROUP BY outcome ORDER BY outcome;
-- rule_coverage
SELECT rule,count(*) AS n,sum(status='PASS') AS passed,sum(status='FAIL') AS failed,sum(status='REVIEW') AS unresolved FROM rule_results GROUP BY rule;
-- duplicated_identities
SELECT isin,count(*) AS n FROM issuers GROUP BY isin HAVING count(*)>1;
-- contradictions
SELECT DISTINCT issuer FROM decisions JOIN rule_results USING(issuer) WHERE outcome='ADVANCE' AND status!='PASS';
-- sensitive
SELECT scenario,issuer,base,alternative,trend_pp,de_x FROM sensitivity WHERE base!=alternative ORDER BY scenario,issuer;
