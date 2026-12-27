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
  href: https://artifacts.apis.io/xenter/hosts/xenter-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xenter-hosts.yml
- group: other
  href: https://artifacts.apis.io/xenter/vendors/xenter-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xenter-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.xenter.io/
- group: auth
  href: https://artifacts.apis.io/xenter/security/xenter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xenter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xenter.io/
- group: company
  title: ''
  type: About
  url: https://www.xenter.io/about
- group: company
  title: ''
  type: Blog
  url: https://www.xenter.io/news
- group: operate
  title: ''
  type: Support
  url: https://www.xenter.io/support
- group: company
  title: ''
  type: Careers
  url: https://www.xenter.io/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xenter.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xenter.io/privacy
- group: start
  title: ''
  type: Login
  url: https://provider.xenter.io
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/xenter-corp
- group: other
  title: ''
  type: Listing
  url: https://www.nasdaqprivatemarket.com/
created: '2026-12-25'
description: 'Xenter, Inc. (Draper, Utah) is a medical device company developing "Physical Intelligence" technology: smart, wireless versions of workhorse devices used to treat and diagnose structural heart, coronary, stroke, vascular disease and cognitive disorders. Device data is transmitted through its XenFi wireless network into the XMD global healthcare cloud and EHRs, and surfaced through XenME patient and provider applications and a Provider Portal; it also runs a cognitive assessment diagnostics program. No public developer API, documentation or API reference was found on its site. Originally surfaced via a secondary-market (Nasdaq Private Market) listing.'
image: https://www.xenter.io/Xenter-logos/RGB/socialshare.png
layout: provider
modified: '2026-12-25'
name: Xenter
nav: Providers
network: true
overview: 'Xenter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Digital Health, and Cardiovascular.


  Xenter''s developer surface includes documentation, engineering blog, support, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 13.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xenter Domain Security
  slug: xenter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: xenter
tags:
- Company
- Medical Devices
- Healthcare
- Digital Health
- Cardiovascular
- Healthcare Cloud
- Wireless
website: https://www.xenter.io/
---
