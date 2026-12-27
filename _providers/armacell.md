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
- group: other
  href: https://artifacts.apis.io/armacell/hosts/armacell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/armacell-hosts.yml
- group: build
  href: https://artifacts.apis.io/armacell/integrations/armacell-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/armacell-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/armacell/vendors/armacell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/armacell-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.armacell.com/
- group: auth
  href: https://artifacts.apis.io/armacell/security/armacell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armacell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.armacell.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.armacell.com/en-GB/global-data-protection-policy
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.armacell.com/en-GB/legal-notice
- group: company
  title: ''
  type: Blog
  url: https://www.armacell.com/en-GB/news-overview
- group: operate
  title: ''
  type: Support
  url: https://www.armacell.com/en-GB/contact-addresses
- group: company
  title: ''
  type: Careers
  url: https://www.armacell.com/en-GB/career
- group: company
  title: ''
  type: Investors
  url: https://www.armacell.com/en-GB/welcome-investor
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/armacell
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ArmacellMultiMedia
- group: other
  title: ''
  type: Whistleblowing
  url: https://armacell.integrityline.com/
created: '2026-12-09'
description: Armacell is a manufacturer of flexible foam insulation and engineered foam products. It is known for Armaflex elastomeric insulation, made since 1954, and ArmaPET PET foam cores, made since 2006, along with brands such as Armaprotect, Armasound, ArmaGel and Austroflex. Its products are used for energy efficiency, condensation control, acoustic control, thermal performance and fire safety in HVAC, industrial, marine and construction applications. Its site (www.armacell.com, operated by Armacell GmbH according to its legal notice) offers product, investor, careers and news pages and a download centre. The site publishes no public developer API, developer portal or API documentation.
image: https://www.armacell.com/themes/custom/armacell_theme/dist/assets/images/logo-lg.png
layout: provider
modified: '2026-12-09'
name: Armacell
nav: Providers
network: true
overview: 'Armacell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insulation, Manufacturing, Building Materials, and Energy Efficiency.


  Armacell''s developer surface includes documentation, engineering blog, support, YouTube channel, and 11 more developer resources.'
plans:
- name: Armacell Plans Pricing
  plan_count: 0
  slug: armacell-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Armacell Rate Limits
  slug: armacell-rate-limits
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 13.2
      score: 5.5
      weight: 0.15
    base: 9.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.63
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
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
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Armacell Domain Security
  slug: armacell-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: armacell
tags:
- Company
- Insulation
- Manufacturing
- Building Materials
- Energy Efficiency
- Foam
- Industrial
website: https://www.armacell.com
---
