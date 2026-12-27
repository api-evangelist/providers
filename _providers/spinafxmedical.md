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
- group: agent
  href: https://artifacts.apis.io/spinafxmedical/llms/spinafxmedical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spinafxmedical-llms.txt
- group: other
  href: https://artifacts.apis.io/spinafxmedical/hosts/spinafxmedical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spinafxmedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/spinafxmedical/vendors/spinafxmedical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spinafxmedical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spinafxmedical/security/spinafxmedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spinafxmedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spinafx.com/
- group: operate
  title: ''
  type: Support
  url: https://spinafx.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spinafx.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://spinafx.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://spinafx.com/team/
- group: company
  title: ''
  type: Investors
  url: https://spinafx.com/investors-media/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spinafx-medical/
created: '2026-12-22'
description: SpinaFX Medical is a Toronto, Canada-based medical treatment solution company developing the Triojection® System, an oxygen-ozone disc therapy delivered as a minimally invasive, image-guided injection for lower back pain caused by disc herniation. Triojection® carries CE Mark under the EU MDR but is not approved by Health Canada or the U.S. FDA. The company publishes clinical evidence, team, investor and news information on its website; no public API or developer program is published.
image: https://spinafx.com/wp-content/themes/astra/spinafx/assets/images/spinafx-logo.svg
layout: provider
modified: '2026-12-24'
name: SpinaFX Medical
nav: Providers
network: true
overview: 'SpinaFX Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Back Pain, and Ozone Therapy.


  SpinaFX Medical''s developer surface includes support and 10 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SpinaFX Medical Domain Security
  slug: spinafxmedical-domain-security
  summary_line: TLSv1.3
slug: spinafxmedical
tags:
- Company
- Medical Devices
- Healthcare
- Back Pain
- Ozone Therapy
- Minimally Invasive Therapy
- Canada
website: https://spinafx.com/
---
