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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/ajaxhealth/hosts/ajaxhealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ajaxhealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/ajaxhealth/vendors/ajaxhealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ajaxhealth-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ajaxhealth.com/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://ajaxhealth.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://ajaxhealth.com/team/
- group: auth
  href: https://artifacts.apis.io/ajaxhealth/security/ajaxhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ajaxhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ajaxhealth.com
- group: other
  href: https://artifacts.apis.io/ajaxhealth/privacy/ajaxhealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ajaxhealth-privacy-policy.yml
coverage:
  checked: 2026-09-23
  detail: Home page provides no machine-readable API specification or documentation.
  evidence:
  - status: 200
    url: https://ajaxhealth.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-23'
description: Ajaxhealth is a global investment firm focused on building and scaling high-quality healthcare businesses. It partners with industry leaders to innovate in medical technology, supporting companies through growth capital and strategic guidance. The firm operates across multiple locations including Menlo Park, New York, Austin, and Los Angeles, and engages in activities such as investing, mentorship, and fostering collaborations to advance healthcare solutions.
image: https://ajaxhealth.com/wp-content/uploads/team-cta.png
layout: provider
modified: '2026-09-23'
name: Ajaxhealth
nav: Providers
network: true
overview: Ajaxhealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Investment, Healthcare, Medical Technology, Venture Capital, and Company.
random_paper: 10
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.65
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ajaxhealth/ajaxhealth-2026-10-11T093519.png
security:
- kind: domain-security
  name: Ajaxhealth Domain Security
  slug: ajaxhealth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ajaxhealth
tags:
- Investment
- Healthcare
- Medical Technology
- Venture Capital
- Company
website: https://ajaxhealth.com
---
