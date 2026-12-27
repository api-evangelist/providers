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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal providing API documentation and sandbox access for CSI's banking APIs.
  name: CSI Developer Portal
  slug: csi-developer-portal
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/csiweb/vendors/csiweb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/csiweb-vendors.yml
- group: auth
  href: https://artifacts.apis.io/csiweb/well-known/csiweb-learning-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/csiweb-learning-security.txt
- group: agent
  href: https://artifacts.apis.io/csiweb/well-known/csiweb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/csiweb-well-known.yml
- group: other
  href: https://artifacts.apis.io/csiweb/hosts/csiweb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/csiweb-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.csiweb.com/contact-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.csiweb.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.csiweb.com/what-to-know/content-hub/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.csiweb.com/
- group: auth
  href: https://artifacts.apis.io/csiweb/security/csiweb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/csiweb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://csiweb.com
created: '2026-12-13'
description: CSI is a leading fintech, regtech and cybersecurity partner offering innovative modern banking technology solutions. It helps businesses grow through core banking, digital banking, customer intelligence, commercial banking, loan origination, and managed services, delivering secure, compliant, and scalable platforms for financial institutions.
image: https://www.csiweb.com/wp-content/uploads/sites/2/2026/12/1924x1134-CSIFeatureImage-HomePage_02.jpg
layout: provider
modified: '2026-12-13'
name: CSI
nav: Providers
network: true
overview: 'CSI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, RegTech, Cybersecurity, and Banking.


  CSI''s developer surface includes support, engineering blog, documentation, and 7 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 20.4
      score: 15.4
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CSI Domain Security
  slug: csiweb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: csiweb
tags:
- Fintech
- RegTech
- Cybersecurity
- Banking
website: https://csiweb.com
---
