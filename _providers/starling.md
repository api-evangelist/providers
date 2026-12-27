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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/starling/llms/starling-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/starling-llms.txt
- group: auth
  href: https://artifacts.apis.io/starling/well-known/starling-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/starling-help-security.txt
- group: agent
  href: https://artifacts.apis.io/starling/well-known/starling-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/starling-well-known.yml
- group: other
  href: https://artifacts.apis.io/starling/hosts/starling-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/starling-hosts.yml
- group: other
  href: https://artifacts.apis.io/starling/vendors/starling-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/starling-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.starlingmedical.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StarlingMedical
- group: auth
  href: https://artifacts.apis.io/starling/security/starling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starling-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://starlingmedical.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://starlingmedical.com/get-started/
- group: company
  title: ''
  type: Newsroom
  url: https://starlingmedical.com/news/
- group: operate
  title: ''
  type: Support
  url: https://help.starlingmedical.com/en/
- group: operate
  title: ''
  type: Contact
  url: https://starlingmedical.com/contact-us/
- group: company
  title: ''
  type: About
  url: https://starlingmedical.com/our-company/
- group: company
  title: ''
  type: Careers
  url: https://starlingmedical.com/job-listings/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wp2.starlingmedical.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wp2.starlingmedical.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/starling-medical
- group: other
  title: ''
  type: X
  url: https://x.com/starlingmedical
created: '2026-12-23'
description: Starling Medical (Starling, YC W22) is a digital health company building a predictive technology platform for the early detection of urinary health issues. Its UrinDx at-home monitoring solution augments the standard of care for managing urinary tract infections (UTIs), giving patients daily at-home monitoring, doctors better care options and payors cost savings. No public developer API is published on its site.
image: https://wp2.starlingmedical.com/wp-content/uploads/2024/08/Starling-logo.png
layout: provider
modified: '2026-12-23'
name: Starling Medical
nav: Providers
network: true
overview: 'Starling Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Medical Devices, and Remote Patient Monitoring.


  Starling Medical''s developer surface includes documentation, getting-started guide, support, and 16 more developer resources.'
plans:
- name: Starling Medical Plans Pricing
  plan_count: 0
  slug: starling-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Starling Medical Rate Limits
  slug: starling-rate-limits
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 17.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 14.3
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
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Starling Medical Domain Security
  slug: starling-domain-security
  summary_line: TLSv1.3 · DMARC
slug: starling
tags:
- Company
- Healthcare
- Digital Health
- Medical Devices
- Remote Patient Monitoring
- Urology
- Y Combinator
website: https://starlingmedical.com/
---
