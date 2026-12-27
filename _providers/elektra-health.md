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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Elektra Health developer portal provides API documentation but no machine‑readable specifications were found.
  name: Elektra Health API
  slug: elektra-health-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/elektra-health/hosts/elektra-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elektra-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/elektra-health/vendors/elektra-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elektra-health-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://elektrahealth.com/press/
- group: auth
  href: https://artifacts.apis.io/elektra-health/security/elektra-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elektra-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elektrahealth.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hub.elektrahealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://hub.elektrahealth.com
- group: docs
  title: ''
  type: APIReference
  url: https://hub.elektrahealth.com
- group: company
  title: ''
  type: Blog
  url: https://elektrahealth.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elektrahealth.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elektrahealth.com/privacy-policy/
coverage:
  checked: '2026-12-01'
  detail: The developer portal at https://hub.elektrahealth.com returns HTML pages without any machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://hub.elektrahealth.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Elektra Health is a digital health platform dedicated to reimagining menopause care for women. The company offers a comprehensive suite of services including clinical care, educational resources, and a supportive community. Through telehealth visits, personalized treatment plans, and evidence‑based content, Elektra aims to empower individuals to manage menopause symptoms without pseudoscience. Their website provides detailed information on services, pricing, and a blog that addresses common concerns and shares patient stories.
image: https://www.elektrahealth.com/wp-content/uploads/2021/01/Sleep.jpg
layout: provider
modified: '2026-11-30'
name: Elektra Health
nav: Providers
network: true
overview: 'Elektra Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Women, Menopause, Telehealth, and Community.


  Elektra Health''s developer surface includes documentation, API reference, engineering blog, and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elektra Health Domain Security
  slug: elektra-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elektra-health
tags:
- Health
- Women
- Menopause
- Telehealth
- Community
website: https://elektrahealth.com
---
