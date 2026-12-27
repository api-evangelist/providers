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
- group: auth
  href: https://artifacts.apis.io/archform/well-known/archform-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/archform-support-security.txt
- group: agent
  href: https://artifacts.apis.io/archform/well-known/archform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/archform-well-known.yml
- group: other
  href: https://artifacts.apis.io/archform/hosts/archform-hosts.yml
  title: ''
  type: Hosts
  url: hosts/archform-hosts.yml
- group: other
  href: https://artifacts.apis.io/archform/vendors/archform-vendors.yml
  title: ''
  type: Vendors
  url: vendors/archform-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.archform.com/
- group: auth
  href: https://artifacts.apis.io/archform/security/archform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archform-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.archform.com/
- group: company
  title: ''
  type: Blog
  url: https://www.archform.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.archform.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.archform.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.archform.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard2.archform.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.archform.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.archform.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/archform/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/archform
created: '2026-12-09'
description: ArchForm (archform.com) is an orthodontic treatment planning platform for in-office clear aligners. Its software takes a scanned .stl file to a treatment setup with automated trimming, segmentation and alignment, and supports direct-print aligners, indirect bonding (IDB) trays, CNC trimming and aligner manufacturing so practices can offer same-day starts and combine braces with aligners. A Y Combinator-backed company surfaced via the API Evangelist harvest backlog; no public developer API or documentation is published on its site.
image: https://cdn.prod.website-files.com/641e5a348be4f22f69167e71/65eebb8a80900716276419dd_Webclip%202.png
layout: provider
modified: '2026-12-09'
name: ArchForm
nav: Providers
network: true
overview: 'ArchForm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Orthodontics, Clear Aligners, Dental Software, and 3D Printing.


  ArchForm''s developer surface includes documentation, engineering blog, support, pricing, signup flow, and 11 more developer resources.'
plans:
- name: ArchForm Plans Pricing
  plan_count: 0
  slug: archform-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: ArchForm Rate Limits
  slug: archform-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 12.1
      score: 13.8
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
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
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ArchForm Domain Security
  slug: archform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: archform
tags:
- Company
- Orthodontics
- Clear Aligners
- Dental Software
- 3D Printing
- Treatment Planning
- Healthcare
website: https://www.archform.com/
---
