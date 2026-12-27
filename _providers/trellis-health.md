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
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.jointrellishealth.com/trust
- group: agent
  href: https://artifacts.apis.io/trellis-health/llms/trellis-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trellis-health-llms.txt
- group: other
  href: https://artifacts.apis.io/trellis-health/hosts/trellis-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trellis-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/trellis-health/vendors/trellis-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trellis-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jointrellishealth.com/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jointrellishealth.com/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/trellis-health/security/trellis-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trellis-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trellis-health/security/trellis-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trellis-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jointrellishealth.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.jointrellishealth.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Trellis Health is a digital health platform focused on supporting women through pregnancy, postpartum, and the broader lifecycle of family health. Leveraging AI-driven insights and integration of medical data from thousands of providers, Trellis offers personalized health guidance, data aggregation, and continuous support for users and employers. The service aims to create generational health by connecting health records, labs, and care across a lifetime, fostering better outcomes and informed decision‑making.
image: https://www.jointrellishealth.com/images/share/trellis-default-v3-1200x630.png
layout: provider
modified: '2026-12-23'
name: Trellis Health
nav: Providers
network: true
overview: Trellis Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Artificial Intelligence, Pregnancy, Postpartum, and Data.
random_paper: 2
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 12.1
      score: 13.4
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trellis Health Domain Security
  slug: trellis-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Trellis Health Trust Center
  slug: trellis-health-trust-center
  summary_line: HIPAA, GDPR
slug: trellis-health
tags:
- Health
- Artificial Intelligence
- Pregnancy
- Postpartum
- Data
website: https://www.jointrellishealth.com/
---
