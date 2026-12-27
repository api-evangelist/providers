---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  href: https://artifacts.apis.io/valgenesis/hosts/valgenesis-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/valgenesis-hosts.yml
- group: build
  href: https://artifacts.apis.io/valgenesis/integrations/valgenesis-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/valgenesis-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/valgenesis/vendors/valgenesis-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/valgenesis-vendors.yml
- group: auth
  href: https://artifacts.apis.io/valgenesis/security/valgenesis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valgenesis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.valgenesis.com/
- group: company
  title: ''
  type: About
  url: https://www.valgenesis.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.valgenesis.com/blog
- group: company
  title: ''
  type: News
  url: https://www.valgenesis.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.valgenesis.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.valgenesis.com/privacy
- group: company
  title: ''
  type: Partners
  url: https://www.valgenesis.com/partners
- group: company
  title: ''
  type: Careers
  url: https://www.valgenesis.com/careers
created: '2026-12-24'
description: ValGenesis, Inc. provides digital validation and quality software for the life sciences industry. The company started in 2005 with the idea that validation could be fully digital. Its AI-enabled ValGenesis Smart GxP Platform brings validation, quality and manufacturing together in one system. It covers digital validation lifecycle management (iVal), cleaning validation (iClean), continued process verification (iCPV), CMC and quality-by-design (iCMC), and operations (iOps). Pharmaceutical, biotech and medical-device manufacturers use these tools for computer software assurance (CSA), commissioning, qualification and validation (CQV), and GxP compliance.
image: https://www.valgenesis.com/hubfs/social-suggested-images/www.valgenesis.comhubfsValGenesis-thumbnail-1.jpg
layout: provider
modified: '2026-12-24'
name: ValGenesis
nav: Providers
network: true
overview: 'ValGenesis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Validation, GxP Compliance, and Quality Management.


  ValGenesis'' developer surface includes engineering blog, product news, support, and 9 more developer resources.'
plans:
- name: ValGenesis Plans Pricing
  plan_count: 0
  slug: valgenesis-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: ValGenesis Rate Limits
  slug: valgenesis-rate-limits
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 12.1
      score: 7.0
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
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
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ValGenesis Domain Security
  slug: valgenesis-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: valgenesis
tags:
- Company
- Life Sciences
- Validation
- GxP Compliance
- Quality Management
- Pharmaceutical Manufacturing
- Artificial Intelligence
website: https://www.valgenesis.com/
---
