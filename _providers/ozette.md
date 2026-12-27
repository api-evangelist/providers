---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ozette/plans/ozette-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ozette-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ozette/llms/ozette-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ozette-llms.txt
- group: agent
  href: https://artifacts.apis.io/ozette/mcp/ozette-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ozette-mcp.yml
- group: other
  href: https://artifacts.apis.io/ozette/hosts/ozette-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ozette-hosts.yml
- group: other
  href: https://artifacts.apis.io/ozette/vendors/ozette-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ozette-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ozette.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ozette.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ozette.com/pricing.html
- group: company
  title: ''
  type: Newsroom
  url: https://ozette.com/news/ozette-announces-new-partnership-with-umoja-biopharma/
- group: auth
  href: https://artifacts.apis.io/ozette/security/ozette-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ozette-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ozette.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://app.ozette.com/mcp
  - status: 200
    url: https://www.ozette.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Ozette provides AI‑powered flow cytometry analysis platforms that digitize biology to give a comprehensive view of the immune system. Their Resolve Analysis Platform and Ozette Lab enable researchers and labs to unlock immune insights, accelerate disease prevention, and support high‑quality data for clinical trials. The company focuses on computational methods, machine learning, and compliance with QMS, GCLP, and security standards.
image: https://ozette.com/images/ozette-share.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.ozette.com.
  name: Ozette MCP Server
  slug: ozette-mcp-yml
modified: '2026-12-18'
name: Ozette
nav: Providers
network: true
overview: 'Ozette is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cytometry, Flow Cytometry, AI Analysis, Managed Service, and Pharma.


  Ozette''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: Ozette Plans Pricing
  plan_count: 3
  slug: ozette-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ozette Domain Security
  slug: ozette-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ozette
tags:
- Cytometry
- Flow Cytometry
- AI Analysis
- Managed Service
- Pharma
- CRO
- Academic
- Data Platform
website: https://www.ozette.com/
---
