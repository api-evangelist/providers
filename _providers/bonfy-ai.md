---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bonfy.AI provides a developer API (details not publicly documented).
  name: Bonfy.AI API
  slug: bonfy-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bonfy-ai/hosts/bonfy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bonfy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/bonfy-ai/vendors/bonfy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bonfy-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bonfy.ai/terms-use
- group: operate
  title: ''
  type: Support
  url: https://help.bonfy.ai/tickets?status=all&view=my_tickets&offset=0
- group: company
  title: ''
  type: Newsroom
  url: https://www.bonfy.ai/newsroom
- group: company
  title: ''
  type: Blog
  url: https://blog.bonfy.ai/
- group: auth
  href: https://artifacts.apis.io/bonfy-ai/security/bonfy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bonfy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bonfy.ai/
- group: commercial
  href: https://artifacts.apis.io/bonfy-ai/terms/bonfy-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bonfy-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bonfy-ai/eligibility/bonfy-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bonfy-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bonfy-ai/ai-preferences/bonfy-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bonfy-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bonfy-ai/data-license/bonfy-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bonfy-ai-data-license.yml
coverage:
  checked: '2026-10-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec found at discovered hosts.
  evidence:
  - status: timeout
    url: https://api.bonfy.ai/openapi.json
  - status: 404
    url: https://www.bonfy.ai/openapi.json
  - status: timeout
    url: https://api.bonfy.ai/v1/openapi.json
  - status: timeout
    url: https://api.bonfy.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-02'
description: Bonfy.AI provides advanced data security solutions for enterprises, protecting against data risks, shadow AI, and ensuring contextual data enforcement across AI agents and platforms. Their offerings include data surface visibility, secure AI systems, and compliance tools for financial services, healthcare, and technology sectors, helping organizations mitigate AI‑driven threats and maintain governance.
image: https://www.bonfy.ai/hubfs/Bonfy-Featured-Image-Homepage.png
layout: provider
modified: '2026-10-02'
name: Bonfy.AI
nav: Providers
network: true
overview: 'Bonfy.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Security, Artificial Intelligence, Enterprise, and Compliance.


  Bonfy.AI''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 11.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.84
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bonfy-ai/bonfy-ai-2026-11-03T122212.png
security:
- kind: domain-security
  name: Bonfy.AI Domain Security
  slug: bonfy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bonfy-ai
tags:
- Company
- Data Security
- Artificial Intelligence
- Enterprise
- Compliance
website: https://www.bonfy.ai/
---
