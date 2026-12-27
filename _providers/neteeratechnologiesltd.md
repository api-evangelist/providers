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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides patient monitoring data APIs (not publicly documented).
  name: Neteera API
  slug: neteera-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/neteeratechnologiesltd/changelog/neteeratechnologiesltd-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neteeratechnologiesltd-changelog.yml
- group: agent
  href: https://artifacts.apis.io/neteeratechnologiesltd/well-known/neteeratechnologiesltd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neteeratechnologiesltd-well-known.yml
- group: other
  href: https://artifacts.apis.io/neteeratechnologiesltd/hosts/neteeratechnologiesltd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neteeratechnologiesltd-hosts.yml
- group: other
  href: https://artifacts.apis.io/neteeratechnologiesltd/vendors/neteeratechnologiesltd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neteeratechnologiesltd-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neteera.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neteera.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.neteera.com/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.neteera.com/whats-new/
- group: auth
  href: https://artifacts.apis.io/neteeratechnologiesltd/security/neteeratechnologiesltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neteeratechnologiesltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.neteera.com
coverage:
  checked: '2026-12-17'
  detail: Documentation pages exist but no machine‑readable OpenAPI or other contract was found despite probing.
  evidence:
  - status: 200
    url: https://www.neteera.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Neteera Technologies provides continuous, contactless patient monitoring solutions using radar sensing technology. Their platform captures micro‑movements of the skin to derive vital signs such as heart rate, respiratory rate, sleep metrics, and motion, delivering AI‑powered health insights to hospitals, senior‑living facilities, post‑acute care, and virtual care settings. By eliminating wearables and cameras, Neteera aims to improve patient outcomes, reduce readmissions, and support clinicians with early detection of clinical deterioration across a range of care environments.
image: https://www.neteera.com/wp-content/uploads/2026/07/homepage-hero-radar-woman-v2-1024x537.jpg
layout: provider
modified: '2026-12-16'
name: Neteera Technologies
nav: Providers
network: true
overview: 'Neteera Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Patient Monitoring, Radar Sensing, Artificial Intelligence, and Continuous Monitoring.


  Neteera Technologies'' developer surface includes changelog and 9 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    base: 11.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neteera Technologies Domain Security
  slug: neteeratechnologiesltd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neteeratechnologiesltd
tags:
- Healthcare
- Patient Monitoring
- Radar Sensing
- Artificial Intelligence
- Continuous Monitoring
website: https://www.neteera.com
---
