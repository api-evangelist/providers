---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.opereit.com
  baseurl_source: declared
  description: The Contracts API from Opereit — 3 operation(s) for contracts.
  name: Opereit Contracts API
  slug: opereit-contracts-api
- baseURL: https://api.opereit.com
  baseurl_source: declared
  description: The Invoice Audits API from Opereit — 3 operation(s) for invoice audits.
  name: Opereit Invoice Audits API
  slug: opereit-invoice-audits-api
arazzos:
- description: Upload a contract, upload and audit an invoice against it, then read the findings.
  name: Opereit — audit a carrier invoice against a contract
  slug: opereit-audit-invoice
artifact_total: 10
collections:
- collection_type: open
  name: Opereit Invoice Auditing Contracts API
  slug: open-opereit-contracts-api
- collection_type: open
  name: Opereit Invoice Auditing Contracts Invoice Audits API
  slug: open-opereit-invoice-audits-api
common:
- group: other
  href: https://artifacts.apis.io/opereit/capabilities/opereit-capability-edges.yml
  title: Opereit Business Capability Map
  type: CapabilityMap
  url: capabilities/opereit-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/opereit/overlays/opereit-invoice-auditing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opereit-invoice-auditing-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.opereit.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.opereit.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developers.opereit.ai/api-reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.opereit.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.opereit.ai/api-reference/introduction
- group: start
  title: ''
  type: Login
  url: https://dashboard.opereit.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opereit
- group: auth
  href: https://artifacts.apis.io/opereit/authentication/opereit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opereit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opereit/security/opereit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opereit-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/opereit/mcp/opereit-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/opereit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opereit/llms/opereit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opereit-llms.txt
- group: agent
  href: https://artifacts.apis.io/opereit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Opereit is a Barcelona-based logistics technology company building AI agents that audit, claim, and recover logistics costs autonomously. Its agents detect carrier invoice discrepancies, identify lost and damaged shipments, and file carrier claims end to end with no human in the loop. The public Opereit Invoice Auditing API lets developers upload carrier contracts (rate cards and surcharges are extracted asynchronously), audit incoming carrier invoices against those contracts, and retrieve the resulting line items and discrepancy findings — building automated cost-recovery workflows without the dashboard. Opereit raised a ~$2.5M pre-seed round led by Seedcamp and Yellow in 2026.
image: https://www.opereit.ai/favicon.png
layout: provider
modified: '2026-07-20'
name: Opereit
nav: Providers
network: true
overview: 'Opereit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Contracts API and Invoice Audits API. Tagged areas include Company, Logistics, Supply Chain, Shipping, and Invoice Auditing.


  The Opereit catalog on APIs.io includes 1 Spectral governance ruleset.


  Opereit''s developer surface includes documentation, API reference, getting-started guide, authentication, and 10 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Opereit API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: opereit-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.26
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 59.0
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 35.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opereit/opereit-2026-08-07T190714.png
security:
- kind: authentication
  name: Opereit Authentication
  slug: opereit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Opereit Domain Security
  slug: opereit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Audit a carrier invoice against a contract
  slug: opereit-audit-carrier-invoice
  url: https://artifacts.apis.io/opereit/skills/opereit-audit-carrier-invoice.md
- name: Review extracted contract rates and surcharges
  slug: opereit-review-contract-rates
  url: https://artifacts.apis.io/opereit/skills/opereit-review-contract-rates.md
slug: opereit
tags:
- Company
- Logistics
- Supply Chain
- Shipping
- Invoice Auditing
- Cost Recovery
- Freight Audit
- Artificial Intelligence
- AI Agents
website: https://www.opereit.ai
---
