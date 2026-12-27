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
- group: design
  href: https://artifacts.apis.io/weefin/conformance/weefin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weefin-conformance.yml
- group: other
  href: https://artifacts.apis.io/weefin/hosts/weefin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/weefin-hosts.yml
- group: other
  href: https://artifacts.apis.io/weefin/vendors/weefin-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/weefin-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.weefin.co/ressource/plans-de-transition-reglementations-labels
- group: company
  title: ''
  type: Newsroom
  url: https://www.weefin.co/de/news/podcast-esg-daten
- group: other
  title: ''
  type: Leadership
  url: https://www.weefin.co/team
- group: docs
  title: ''
  type: Documentation
  url: https://www.weefin.co/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://www.weefin.co/en/ressource/how-do-yo-setup-good-shareholder-engagement-process
- group: auth
  href: https://artifacts.apis.io/weefin/security/weefin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weefin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.weefin.co/
- group: company
  title: ''
  type: Blog
  url: https://www.weefin.co/blog
- group: operate
  title: ''
  type: Support
  url: https://www.weefin.co/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weefin.co/private-policy
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.weefin.co/legal-notices
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weefin/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC9rRBPyfarvyuQTstFcMPSw
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/weefin
created: '2026-12-24'
description: WeeFin (WeeFin SAS, Paris, France) is an impact fintech founded in 2018 for professional investors. Its SaaS platform ESG Connect lets asset managers, asset owners, wealth managers and banks centralise their ESG data, run sustainability calculations and in-house methodologies, monitor portfolios and controversies, simulate portfolio impact, steer shareholder engagement, and produce regulatory reporting such as SFDR and EET. It also offers a WeeFin AI research agent for sustainability analysis. No public developer documentation or API reference was found on its site.
image: https://cdn.prod.website-files.com/64132b9883004a1d2f5ab8e3/64380825b6fe4802489d452a_Header%20Home%20page.png
layout: provider
modified: '2026-12-24'
name: WeeFin
nav: Providers
network: true
overview: 'WeeFin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ESG, Sustainable Finance, Fintech, and Asset Management.


  WeeFin''s developer surface includes pricing, documentation, getting-started guide, engineering blog, support, YouTube channel, and 11 more developer resources.'
plans:
- name: WeeFin Plans Pricing
  plan_count: 0
  slug: weefin-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: WeeFin Rate Limits
  slug: weefin-rate-limits
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    base: 14.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WeeFin Domain Security
  slug: weefin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: weefin
tags:
- Company
- ESG
- Sustainable Finance
- Fintech
- Asset Management
- Regulatory Reporting
- Software-as-a-Service
website: https://www.weefin.co/
---
