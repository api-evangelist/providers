---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: true
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 91.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 5
  name: CrawlCheck Agentic Access
  operation_count: 301
  slug: crawlcheck-io-agentic-access
  summary_line: 301 operations · 71 acting · 5 human-in-the-loop
api_count: 4
apis:
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Changes API from CrawlCheck — operations for changes.
  name: CrawlCheck Changes API
  slug: crawlcheck-io-changes-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: 'The core contract: what an agent needs before it acts. These operations are the core contract. They stay at /api/v1 and keep answering for at least 180 days after any /api/v2 is announced; their stabl'
  name: CrawlCheck Core API
  slug: crawlcheck-io-core-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Incident API from CrawlCheck — operations for incident.
  name: CrawlCheck Incident API
  slug: crawlcheck-io-incident-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Mcp API from CrawlCheck — operations for mcp.
  name: CrawlCheck MCP API
  slug: crawlcheck-io-mcp-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: Manage access, usage, removal requests, and disputes.
  name: CrawlCheck Access and disputes API
  slug: crawlcheck-io-access-and-disputes-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: Check business facts and measure visibility or citation in search and answer engines.
  name: CrawlCheck Business and visibility API
  slug: crawlcheck-io-business-and-visibility-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: Discover registered capabilities and check certificate or endpoint evidence.
  name: CrawlCheck Certificates and registry API
  slug: crawlcheck-io-certificates-and-registry-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: Access datasets, snapshots, public statistics, and research feeds.
  name: CrawlCheck Data and research API
  slug: crawlcheck-io-data-and-research-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: Inspect domain control, crawler identity, content-use rights, and origin signals.
  name: CrawlCheck Domain and crawler controls API
  slug: crawlcheck-io-domain-and-crawler-controls-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: Retrieve or verify signed receipts, proof records, logs, and lineage.
  name: CrawlCheck Evidence and verification API
  slug: crawlcheck-io-evidence-and-verification-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: Plan fixes, estimate their impact, and manage rollback records.
  name: CrawlCheck Fixes and remediation API
  slug: crawlcheck-io-fixes-and-remediation-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: Track changes, incidents, and monitored events, and manage delivery subscriptions.
  name: CrawlCheck Monitoring and webhooks API
  slug: crawlcheck-io-monitoring-and-webhooks-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: Resolve signed domain records, evaluate policy and obtain decisions before taking action.
  name: CrawlCheck Resolve and preflight API
  slug: crawlcheck-io-resolve-and-preflight-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: Run crawler measurements and read reports, findings, and tool results.
  name: CrawlCheck Scanning and reports API
  slug: crawlcheck-io-scanning-and-reports-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: Find standards, schemas, service status, request budgets, and developer resources.
  name: CrawlCheck Service and developer reference API
  slug: crawlcheck-io-service-and-developer-reference-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Accuracy API from CrawlCheck, for accuracy.
  name: CrawlCheck Accuracy API
  slug: crawlcheck-io-accuracy-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Adoption API from CrawlCheck, for adoption.
  name: CrawlCheck Adoption API
  slug: crawlcheck-io-adoption-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Agent Lens API from CrawlCheck, for agent lens.
  name: CrawlCheck Agent Lens API
  slug: crawlcheck-io-agent-lens-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Agentic Web Map API from CrawlCheck, for agentic web map.
  name: CrawlCheck Agentic Web Map API
  slug: crawlcheck-io-agentic-web-map-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 3
  description: The Ai Classifiers API from CrawlCheck, for ai classifiers.
  name: CrawlCheck Ai Classifiers API
  slug: crawlcheck-io-ai-classifiers-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Ai Recommends API from CrawlCheck, for ai recommends.
  name: CrawlCheck Ai Recommends API
  slug: crawlcheck-io-ai-recommends-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Anchor API from CrawlCheck, for anchor.
  name: CrawlCheck Anchor API
  slug: crawlcheck-io-anchor-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Backup API from CrawlCheck, for backup.
  name: CrawlCheck Backup API
  slug: crawlcheck-io-backup-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Batch API from CrawlCheck, for batch.
  name: CrawlCheck Batch API
  slug: crawlcheck-io-batch-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Benchmark API from CrawlCheck, for benchmark.
  name: CrawlCheck Benchmark API
  slug: crawlcheck-io-benchmark-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Best Source API from CrawlCheck, for best source.
  name: CrawlCheck Best Source API
  slug: crawlcheck-io-best-source-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Budgets API from CrawlCheck, for budgets.
  name: CrawlCheck Budgets API
  slug: crawlcheck-io-budgets-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Builds API from CrawlCheck, for builds.
  name: CrawlCheck Builds API
  slug: crawlcheck-io-builds-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Bundle API from CrawlCheck, for bundle.
  name: CrawlCheck Bundle API
  slug: crawlcheck-io-bundle-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Business API from CrawlCheck, for business.
  name: CrawlCheck Business API
  slug: crawlcheck-io-business-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Capabilities API from CrawlCheck, for capabilities.
  name: CrawlCheck Capabilities API
  slug: crawlcheck-io-capabilities-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 5
  description: The Census API from CrawlCheck, for census.
  name: CrawlCheck Census API
  slug: crawlcheck-io-census-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Certificate API from CrawlCheck, for certificate.
  name: CrawlCheck Certificate API
  slug: crawlcheck-io-certificate-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Certificates API from CrawlCheck, for certificates.
  name: CrawlCheck Certificates API
  slug: crawlcheck-io-certificates-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Cited By API from CrawlCheck, for cited by.
  name: CrawlCheck Cited By API
  slug: crawlcheck-io-cited-by-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Claims API from CrawlCheck, for claims.
  name: CrawlCheck Claims API
  slug: crawlcheck-io-claims-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Compliance API from CrawlCheck, for compliance.
  name: CrawlCheck Compliance API
  slug: crawlcheck-io-compliance-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Conduct API from CrawlCheck, for conduct.
  name: CrawlCheck Conduct API
  slug: crawlcheck-io-conduct-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Conformance API from CrawlCheck, for conformance.
  name: CrawlCheck Conformance API
  slug: crawlcheck-io-conformance-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Content Clock API from CrawlCheck, for content clock.
  name: CrawlCheck Content Clock API
  slug: crawlcheck-io-content-clock-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Corpus API from CrawlCheck, for corpus.
  name: CrawlCheck Corpus API
  slug: crawlcheck-io-corpus-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Corroboration API from CrawlCheck, for corroboration.
  name: CrawlCheck Corroboration API
  slug: crawlcheck-io-corroboration-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Data API from CrawlCheck, for data.
  name: CrawlCheck Data API
  slug: crawlcheck-io-data-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 3
  description: The Datasets API from CrawlCheck, for datasets.
  name: CrawlCheck Datasets API
  slug: crawlcheck-io-datasets-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Decisions API from CrawlCheck, for decisions.
  name: CrawlCheck Decisions API
  slug: crawlcheck-io-decisions-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Deploy API from CrawlCheck, for deploy.
  name: CrawlCheck Deploy API
  slug: crawlcheck-io-deploy-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Depth API from CrawlCheck, for depth.
  name: CrawlCheck Depth API
  slug: crawlcheck-io-depth-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  conformant_ops: 2
  description: The Disputes API from CrawlCheck, for disputes.
  name: CrawlCheck Disputes API
  slug: crawlcheck-io-disputes-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Dns Query API from CrawlCheck, for dns query.
  name: CrawlCheck Dns Query API
  slug: crawlcheck-io-dns-query-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Domain API from CrawlCheck, for domain.
  name: CrawlCheck Domain API
  slug: crawlcheck-io-domain-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Engines API from CrawlCheck, for engines.
  name: CrawlCheck Engines API
  slug: crawlcheck-io-engines-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Entity API from CrawlCheck, for entity.
  name: CrawlCheck Entity API
  slug: crawlcheck-io-entity-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Evidence API from CrawlCheck, for evidence.
  name: CrawlCheck Evidence API
  slug: crawlcheck-io-evidence-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Evidence Packet API from CrawlCheck, for evidence packet.
  name: CrawlCheck Evidence Packet API
  slug: crawlcheck-io-evidence-packet-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Explain API from CrawlCheck, for explain.
  name: CrawlCheck Explain API
  slug: crawlcheck-io-explain-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Fact Lag API from CrawlCheck, for fact lag.
  name: CrawlCheck Fact Lag API
  slug: crawlcheck-io-fact-lag-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Facts API from CrawlCheck, for facts.
  name: CrawlCheck Facts API
  slug: crawlcheck-io-facts-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Failure Policy API from CrawlCheck, for failure policy.
  name: CrawlCheck Failure Policy API
  slug: crawlcheck-io-failure-policy-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Feeds API from CrawlCheck, for feeds.
  name: CrawlCheck Feeds API
  slug: crawlcheck-io-feeds-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Field Check API from CrawlCheck, for field check.
  name: CrawlCheck Field Check API
  slug: crawlcheck-io-field-check-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Fix API from CrawlCheck, for fix.
  name: CrawlCheck Fix API
  slug: crawlcheck-io-fix-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Fix Recommendations API from CrawlCheck, for fix recommendations.
  name: CrawlCheck Fix Recommendations API
  slug: crawlcheck-io-fix-recommendations-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Flow API from CrawlCheck, for flow.
  name: CrawlCheck Flow API
  slug: crawlcheck-io-flow-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Graph API from CrawlCheck, for graph.
  name: CrawlCheck Graph API
  slug: crawlcheck-io-graph-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The High Risk API from CrawlCheck, for high risk.
  name: CrawlCheck High Risk API
  slug: crawlcheck-io-high-risk-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Holds API from CrawlCheck, for holds.
  name: CrawlCheck Holds API
  slug: crawlcheck-io-holds-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Identity Divergence API from CrawlCheck, for identity divergence.
  name: CrawlCheck Identity Divergence API
  slug: crawlcheck-io-identity-divergence-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Impact API from CrawlCheck, for impact.
  name: CrawlCheck Impact API
  slug: crawlcheck-io-impact-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Impersonation API from CrawlCheck, for impersonation.
  name: CrawlCheck Impersonation API
  slug: crawlcheck-io-impersonation-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Index Coverage API from CrawlCheck, for index coverage.
  name: CrawlCheck Index Coverage API
  slug: crawlcheck-io-index-coverage-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Keys API from CrawlCheck, for keys.
  name: CrawlCheck Keys API
  slug: crawlcheck-io-keys-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Lanes API from CrawlCheck, for lanes.
  name: CrawlCheck Lanes API
  slug: crawlcheck-io-lanes-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Licence API from CrawlCheck, for licence.
  name: CrawlCheck Licence API
  slug: crawlcheck-io-licence-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Lineage API from CrawlCheck, for lineage.
  name: CrawlCheck Lineage API
  slug: crawlcheck-io-lineage-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Lineage Coverage API from CrawlCheck, for lineage coverage.
  name: CrawlCheck Lineage Coverage API
  slug: crawlcheck-io-lineage-coverage-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Locate API from CrawlCheck, for locate.
  name: CrawlCheck Locate API
  slug: crawlcheck-io-locate-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Log API from CrawlCheck, for log.
  name: CrawlCheck Log API
  slug: crawlcheck-io-log-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Machine Record API from CrawlCheck, for machine record.
  name: CrawlCheck Machine Record API
  slug: crawlcheck-io-machine-record-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Metrics API from CrawlCheck, for metrics.
  name: CrawlCheck Metrics API
  slug: crawlcheck-io-metrics-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Misquote API from CrawlCheck, for misquote.
  name: CrawlCheck Misquote API
  slug: crawlcheck-io-misquote-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Monitor API from CrawlCheck, for monitor.
  name: CrawlCheck Monitor API
  slug: crawlcheck-io-monitor-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Network API from CrawlCheck, for network.
  name: CrawlCheck Network API
  slug: crawlcheck-io-network-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The North Star API from CrawlCheck, for north star.
  name: CrawlCheck North Star API
  slug: crawlcheck-io-north-star-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Ns API from CrawlCheck, for ns.
  name: CrawlCheck Ns API
  slug: crawlcheck-io-ns-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Observation API from CrawlCheck, for observation.
  name: CrawlCheck Observation API
  slug: crawlcheck-io-observation-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Observe API from CrawlCheck, for observe.
  name: CrawlCheck Observe API
  slug: crawlcheck-io-observe-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Observers API from CrawlCheck, for observers.
  name: CrawlCheck Observers API
  slug: crawlcheck-io-observers-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Organization API from CrawlCheck, for organization.
  name: CrawlCheck Organization API
  slug: crawlcheck-io-organization-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Origin API from CrawlCheck, for origin.
  name: CrawlCheck Origin API
  slug: crawlcheck-io-origin-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Outcome API from CrawlCheck, for outcome.
  name: CrawlCheck Outcome API
  slug: crawlcheck-io-outcome-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Outcomes API from CrawlCheck, for outcomes.
  name: CrawlCheck Outcomes API
  slug: crawlcheck-io-outcomes-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Phone Reputation API from CrawlCheck, for phone reputation.
  name: CrawlCheck Phone Reputation API
  slug: crawlcheck-io-phone-reputation-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Policy API from CrawlCheck, for policy.
  name: CrawlCheck Policy API
  slug: crawlcheck-io-policy-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Portfolio API from CrawlCheck, for portfolio.
  name: CrawlCheck Portfolio API
  slug: crawlcheck-io-portfolio-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Preflight API from CrawlCheck, for preflight.
  name: CrawlCheck Preflight API
  slug: crawlcheck-io-preflight-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Private API from CrawlCheck, for private.
  name: CrawlCheck Private API
  slug: crawlcheck-io-private-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Public API from CrawlCheck, for public.
  name: CrawlCheck Public API
  slug: crawlcheck-io-public-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Query API from CrawlCheck, for query.
  name: CrawlCheck Query API
  slug: crawlcheck-io-query-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Read Equivalence API from CrawlCheck, for read equivalence.
  name: CrawlCheck Read Equivalence API
  slug: crawlcheck-io-read-equivalence-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Receipt API from CrawlCheck, for receipt.
  name: CrawlCheck Receipt API
  slug: crawlcheck-io-receipt-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Receipts API from CrawlCheck, for receipts.
  name: CrawlCheck Receipts API
  slug: crawlcheck-io-receipts-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Reconstruction API from CrawlCheck, for reconstruction.
  name: CrawlCheck Reconstruction API
  slug: crawlcheck-io-reconstruction-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Registry API from CrawlCheck, for registry.
  name: CrawlCheck Registry API
  slug: crawlcheck-io-registry-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Removal API from CrawlCheck, for removal.
  name: CrawlCheck Removal API
  slug: crawlcheck-io-removal-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Reports API from CrawlCheck, for reports.
  name: CrawlCheck Reports API
  slug: crawlcheck-io-reports-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Resolve API from CrawlCheck, for resolve.
  name: CrawlCheck Resolve API
  slug: crawlcheck-io-resolve-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Resolve Prefix API from CrawlCheck, for resolve prefix.
  name: CrawlCheck Resolve Prefix API
  slug: crawlcheck-io-resolve-prefix-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Rights API from CrawlCheck, for rights.
  name: CrawlCheck Rights API
  slug: crawlcheck-io-rights-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Rights Feed API from CrawlCheck, for rights feed.
  name: CrawlCheck Rights Feed API
  slug: crawlcheck-io-rights-feed-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Rollback API from CrawlCheck, for rollback.
  name: CrawlCheck Rollback API
  slug: crawlcheck-io-rollback-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Rules API from CrawlCheck, for rules.
  name: CrawlCheck Rules API
  slug: crawlcheck-io-rules-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Said API from CrawlCheck, for said.
  name: CrawlCheck Said API
  slug: crawlcheck-io-said-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Sbom API from CrawlCheck, for sbom.
  name: CrawlCheck Sbom API
  slug: crawlcheck-io-sbom-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Scan API from CrawlCheck, for scan.
  name: CrawlCheck Scan API
  slug: crawlcheck-io-scan-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Schema API from CrawlCheck, for schema.
  name: CrawlCheck Schema API
  slug: crawlcheck-io-schema-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Schemas API from CrawlCheck, for schemas.
  name: CrawlCheck Schemas API
  slug: crawlcheck-io-schemas-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The SDK API from CrawlCheck, for sdk.
  name: CrawlCheck SDK API
  slug: crawlcheck-io-sdk-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Security API from CrawlCheck, for security.
  name: CrawlCheck Security API
  slug: crawlcheck-io-security-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Served API from CrawlCheck, for served.
  name: CrawlCheck Served API
  slug: crawlcheck-io-served-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Share API from CrawlCheck, for share.
  name: CrawlCheck Share API
  slug: crawlcheck-io-share-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Share Of Preflight API from CrawlCheck, for share of preflight.
  name: CrawlCheck Share Of Preflight API
  slug: crawlcheck-io-share-of-preflight-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Slo API from CrawlCheck, for slo.
  name: CrawlCheck Slo API
  slug: crawlcheck-io-slo-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Snapshot API from CrawlCheck, for snapshot.
  name: CrawlCheck Snapshot API
  slug: crawlcheck-io-snapshot-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Staple API from CrawlCheck, for staple.
  name: CrawlCheck Staple API
  slug: crawlcheck-io-staple-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Status API from CrawlCheck, for status.
  name: CrawlCheck Status API
  slug: crawlcheck-io-status-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Supply API from CrawlCheck, for supply.
  name: CrawlCheck Supply API
  slug: crawlcheck-io-supply-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Task Canaries API from CrawlCheck, for task canaries.
  name: CrawlCheck Task Canaries API
  slug: crawlcheck-io-task-canaries-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Telemetry API from CrawlCheck, for telemetry.
  name: CrawlCheck Telemetry API
  slug: crawlcheck-io-telemetry-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Tls Posture API from CrawlCheck, for tls posture.
  name: CrawlCheck Tls Posture API
  slug: crawlcheck-io-tls-posture-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Tool API from CrawlCheck, for tool.
  name: CrawlCheck Tool API
  slug: crawlcheck-io-tool-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Trace API from CrawlCheck, for trace.
  name: CrawlCheck Trace API
  slug: crawlcheck-io-trace-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Traffic Index API from CrawlCheck, for traffic index.
  name: CrawlCheck Traffic Index API
  slug: crawlcheck-io-traffic-index-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Usage API from CrawlCheck, for usage.
  name: CrawlCheck Usage API
  slug: crawlcheck-io-usage-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Verdict API from CrawlCheck, for verdict.
  name: CrawlCheck Verdict API
  slug: crawlcheck-io-verdict-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Verify API from CrawlCheck, for verify.
  name: CrawlCheck Verify API
  slug: crawlcheck-io-verify-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Video API from CrawlCheck, for video.
  name: CrawlCheck Video API
  slug: crawlcheck-io-video-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Visitor API from CrawlCheck, for visitor.
  name: CrawlCheck Visitor API
  slug: crawlcheck-io-visitor-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Whatif API from CrawlCheck, for whatif.
  name: CrawlCheck Whatif API
  slug: crawlcheck-io-whatif-api
- baseURL: https://crawlcheck.io
  baseurl_source: declared
  description: The Workflow API from CrawlCheck, for workflow.
  name: CrawlCheck Workflow API
  slug: crawlcheck-io-workflow-api
artifact_total: 168
asyncapis:
- description: ''
  name: Crawlcheck Io Webhooks
  slug: crawlcheck-io-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/crawlcheck-io/scopes/crawlcheck-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/crawlcheck-io-scopes.yml
- group: auth
  title: ''
  type: Compliance
  url: https://crawlcheck.io/trust
- group: auth
  href: https://artifacts.apis.io/crawlcheck-io/security/crawlcheck-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/crawlcheck-io-trust-center.yml
- group: other
  href: https://artifacts.apis.io/crawlcheck-io/capabilities/crawlcheck-io-capability-edges.yml
  title: CrawlCheck Business Capability Map
  type: CapabilityMap
  url: capabilities/crawlcheck-io-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/crawlcheck-io/mcp/crawlcheck-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crawlcheck-io-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/crawlcheck-io/asyncapi/crawlcheck-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/crawlcheck-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/crawlcheck-io/agentic-access/crawlcheck-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crawlcheck-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/crawlcheck-io/rate-limits/crawlcheck-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crawlcheck-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crawlcheck-io/plans/crawlcheck-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawlcheck-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crawlcheck-io/rules/crawlcheck-io-spectral.yaml
  title: CrawlCheck OpenAPI contract lint policy (provider-authored)
  type: Spectral
  url: rules/crawlcheck-io-spectral.yaml
- group: design
  title: CrawlCheck Spectral ruleset (provider-hosted)
  type: Spectral
  url: https://crawlcheck.io/openapi/spectral.yaml
- group: design
  href: https://artifacts.apis.io/crawlcheck-io/json-ld/crawlcheck-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crawlcheck-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/crawlcheck-io/vocabulary/crawlcheck-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crawlcheck-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/crawlcheck-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crawlcheck-io/data-model/crawlcheck-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crawlcheck-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/crawlcheck-io/changelog/crawlcheck-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crawlcheck-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/crawlcheck-io/conventions/crawlcheck-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crawlcheck-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/crawlcheck-io/sandbox/crawlcheck-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crawlcheck-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/crawlcheck-io/authentication/crawlcheck-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crawlcheck-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/crawlcheck-io/lifecycle/crawlcheck-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/crawlcheck-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crawlcheck-io/lifecycle/crawlcheck-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crawlcheck-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crawlcheck-io/errors/crawlcheck-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crawlcheck-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crawlcheck-io/conformance/crawlcheck-io-conformance.json
  title: CrawlCheck declared conformance (provider-authored)
  type: Conformance
  url: conformance/crawlcheck-io-conformance.json
- group: design
  href: https://artifacts.apis.io/crawlcheck-io/conformance/crawlcheck-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crawlcheck-io-conformance.yml
- group: other
  title: CrawlCheck signed evidence verification overlay (provider-hosted)
  type: Overlay
  url: https://crawlcheck.io/openapi/agent-evidence.overlay.json
- group: other
  href: https://artifacts.apis.io/crawlcheck-io/overlays/crawlcheck-io-agent-evidence-overlay.json
  title: ''
  type: Overlay
  url: overlays/crawlcheck-io-agent-evidence-overlay.json
- group: other
  href: https://artifacts.apis.io/crawlcheck-io/overlays/crawlcheck-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crawlcheck-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/crawlcheck-io/llms/crawlcheck-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crawlcheck-io-llms.txt
- group: other
  href: https://artifacts.apis.io/crawlcheck-io/a2a/crawlcheck-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/crawlcheck-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/crawlcheck-io/mcp/crawlcheck-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crawlcheck-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/crawlcheck-io/well-known/crawlcheck-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crawlcheck-io-security.txt
- group: agent
  href: https://artifacts.apis.io/crawlcheck-io/well-known/crawlcheck-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crawlcheck-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/crawlcheck-io/hosts/crawlcheck-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crawlcheck-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/crawlcheck-io/integrations/crawlcheck-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crawlcheck-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/crawlcheck-io/vendors/crawlcheck-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crawlcheck-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/crawlcheck-io/packages/crawlcheck-io-packages.yml
  title: ''
  type: Packages
  url: packages/crawlcheck-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/crawlcheck-io/security/crawlcheck-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crawlcheck-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crawlcheck-io/security/crawlcheck-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawlcheck-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crawlcheck.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://crawlcheck.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://crawlcheck.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://crawlcheck.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://crawlcheck.io/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://crawlcheck.io/contact
- group: company
  title: ''
  type: Blog
  url: https://crawlcheck.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://crawlcheck.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://crawlcheck.io/pricing
- group: start
  title: ''
  type: Login
  url: https://crawlcheck.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crawlcheck.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crawlcheck.io/policy
- group: build
  title: ''
  type: SDKs
  url: https://crawlcheck.io/sdk
- group: operate
  title: ''
  type: StatusPage
  url: https://crawlcheck.io/status
- group: auth
  title: ''
  type: TrustCenter
  url: https://crawlcheck.io/trust
- group: auth
  title: ''
  type: Security
  url: https://crawlcheck.io/security
- group: company
  title: ''
  type: Newsroom
  url: https://crawlcheck.io/press
- group: start
  title: ''
  type: Sandbox
  url: https://crawlcheck.io/directory/playground
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/emmanuelorta/crawlcheck-core
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@crawlcheck
- group: commercial
  href: https://artifacts.apis.io/crawlcheck-io/terms/crawlcheck-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crawlcheck-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crawlcheck-io/privacy/crawlcheck-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crawlcheck-io-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/crawlcheck-io/data-license/crawlcheck-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crawlcheck-io-data-license.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://crawlcheck.io/apis.json
- group: docs
  title: ''
  type: OpenAPI
  url: https://crawlcheck.io/openapi.json
- group: other
  title: ''
  type: APICatalog
  url: https://crawlcheck.io/.well-known/api-catalog
- group: agent
  title: ''
  type: MCPServerCard
  url: https://crawlcheck.io/.well-known/mcp/server-card.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://crawlcheck.io/.well-known/agent-skills/index.json
- group: other
  title: ''
  type: AgentCard
  url: https://crawlcheck.io/.well-known/agent-card.json
- group: operate
  title: ''
  type: RateLimits
  url: https://crawlcheck.io/api/v1/budgets
- group: other
  title: ''
  type: SBOM
  url: https://crawlcheck.io/api/v1/sbom
- group: start
  title: ''
  type: MCPRegistry
  url: https://registry.modelcontextprotocol.io/v0/servers?search=io.github.emmanuelorta/crawlcheck
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://crawlcheck.io/.well-known/skills/index.json
- group: other
  title: ''
  type: Subprocessors
  url: https://crawlcheck.io/trust#subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://crawlcheck.io/trust#data
- group: operate
  title: ''
  type: IncidentNotification
  url: https://crawlcheck.io/security#incidents
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://crawlcheck.io/policy#deletion
- group: other
  title: ''
  type: ExitAssistance
  url: https://crawlcheck.io/trust#retention
- group: other
  title: ''
  type: NoticeAndAction
  url: https://crawlcheck.io/policy#removal
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://crawlcheck.io/accessibility
- group: operate
  title: ''
  type: SupportLifetime
  url: https://crawlcheck.io/docs/api/compatibility
- group: other
  title: ''
  type: AcceptableUse
  url: https://crawlcheck.io/terms
- group: learn
  title: ''
  type: TrainingDataSummary
  url: https://crawlcheck.io/policy#ai
- group: other
  title: ''
  type: AITransparency
  url: https://crawlcheck.io/policy#ai
- group: other
  title: ''
  type: TransparencyReport
  url: https://crawlcheck.io/trust#numbers
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://crawlcheck.io/policy#gpc
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://crawlcheck.io/.well-known/gpc.json
- group: other
  title: ''
  type: AgeAssurance
  url: https://crawlcheck.io/terms#age
- group: commercial
  title: ''
  type: FinOps
  url: https://crawlcheck.io/finops.yaml
- group: docs
  title: ''
  type: AIPreferences
  url: https://crawlcheck.io/ai-preferences.yaml
- group: other
  title: ''
  type: Eligibility
  url: https://crawlcheck.io/eligibility.yaml
- group: operate
  title: ''
  type: Deprecation
  url: https://crawlcheck.io/deprecation.json
- group: build
  title: ''
  type: Postman
  url: https://crawlcheck.io/postman/crawlcheck-api.postman_collection.json
- group: docs
  title: ''
  type: OpenAPI
  url: https://crawlcheck.io/openapi-3.2.json
created: '2026-11-04'
description: 'CrawlCheck (crawlcheck.io, owned and operated by VSNARY per its terms of service) checks whether AI systems can read a website: it shows what ChatGPT, Claude, Perplexity and Google crawlers actually get from a site and returns a free A-F grade with every problem named. It offers scheduled monitoring with regression alerts, paid fixes, executive reports, free tools (agent lens, robots.txt and llms.txt audits, Googlebot check, entity map validator), a site registry, datasets, a browser extension, and a developer API with MCP server, OpenAPI, and npm/PyPI SDKs.'
image: https://crawlcheck.io/og.png
json_schemas:
- name: CrawlCheck decision (DecisionV1)
  property_count: 31
  slug: crawlcheck-io-decision-v1
- name: DisputeResolutionV1
  property_count: 13
  slug: crawlcheck-io-dispute-resolution-v1
- name: EvidenceBundleV1
  property_count: 12
  slug: crawlcheck-io-evidence-bundle-v1
- name: FixOutcomesV1
  property_count: 15
  slug: crawlcheck-io-fix-outcomes-v1
- name: MachineRecordV1
  property_count: 15
  slug: crawlcheck-io-machine-record-v1
- name: PublicReportV1
  property_count: 33
  slug: crawlcheck-io-public-report-v1
- name: RemediationReceiptV1
  property_count: 13
  slug: crawlcheck-io-remediation-receipt-v1
- name: CrawlCheck batch resolve (ResolveBatchV1)
  property_count: 6
  slug: crawlcheck-io-resolve-batch-v1
- name: CrawlCheck resolve answer (ResolveV1)
  property_count: 43
  slug: crawlcheck-io-resolve
- name: CrawlCheck resolve answer (ResolveV1)
  property_count: 44
  slug: crawlcheck-io-resolve-v1
- name: RulebookV1
  property_count: 12
  slug: crawlcheck-io-rulebook-v1
- name: ScanRecord
  property_count: 12
  slug: crawlcheck-io-scan-record
- name: VerifyResult
  property_count: 4
  slug: crawlcheck-io-verify-result
jsonld:
- class_count: 20
  name: Crawlcheck Io Context
  property_count: 196
  slug: crawlcheck-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at crawlcheck.io; 29 tools listed.
  name: CrawlCheck MCP Server
  slug: crawlcheck-mcp-server
modified: '2026-12-16'
name: CrawlCheck
nav: Providers
network: true
overview: 'CrawlCheck publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 139 APIs, including Changes API, Core API, Incident API, and 136 more. Tagged areas include Company, AI Crawlers, SEO, Website Auditing, and Agentic Web.


  The CrawlCheck catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CrawlCheck''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 85 more developer resources.'
plans:
- name: CrawlCheck Plans Pricing
  plan_count: 10
  slug: crawlcheck-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 6
  name: CrawlCheck Rate Limits
  slug: crawlcheck-io-rate-limits
rules:
- authorship: provider
  effective_rule_count: 42
  extends:
  - spectral:oas
  name: CrawlCheck — spectral rules
  rule_count: 1
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 2
  slug: crawlcheck-io-spectral
scopes:
- name: CrawlCheck Scopes
  scope_count: 3
  slug: crawlcheck-io-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 100.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 11.63
      facet: regulatory
      mean: 15.1
      score: 92.6
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 84.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 105.59
  coverage:
    artifact_dirs: 41
    catalog_earned: 107.3
    catalog_earned_first_party: 42.0
    catalog_gap: 7.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 88.6
    contract_quality: 79.8
    developer_ergonomics: 76.2
    discoverability: 98.3
    operational_transparency: 85.7
  previous_composite: 100.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 98.6
      total: 139
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 92.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
security:
- kind: authentication
  name: CrawlCheck Authentication
  slug: crawlcheck-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CrawlCheck Domain Security
  slug: crawlcheck-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CrawlCheck Vulnerability Disclosure
  slug: crawlcheck-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CrawlCheck Trust Center
  slug: crawlcheck-io-trust-center
  summary_line: GDPR
skill_count: 4
skills:
- name: audit-and-fix-a-site
  slug: crawlcheck-io-audit-and-fix-a-site
  url: https://artifacts.apis.io/crawlcheck-io/skills/crawlcheck-io-audit-and-fix-a-site.md
- name: preflight-before-acting
  slug: crawlcheck-io-preflight-before-acting
  url: https://artifacts.apis.io/crawlcheck-io/skills/crawlcheck-io-preflight-before-acting.md
- name: verify-crawler-access
  slug: crawlcheck-io-verify-crawler-access
  url: https://artifacts.apis.io/crawlcheck-io/skills/crawlcheck-io-verify-crawler-access.md
- name: vet-an-mcp-server
  slug: crawlcheck-io-vet-an-mcp-server
  url: https://artifacts.apis.io/crawlcheck-io/skills/crawlcheck-io-vet-an-mcp-server.md
slug: crawlcheck-io
tags:
- Company
- AI Crawlers
- SEO
- Website Auditing
- Agentic Web
- llms.txt
- MCP
- Monitoring
website: https://crawlcheck.io/
---
