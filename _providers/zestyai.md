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
api_count: 1
apis:
- description: ZestyAI states on its product pages that, for system-wide deployment, it offers batch processing and API integration of its property risk models (such as Z-FIRE wildfire scores) across underwriting, r
  name: ZestyAI Property Risk API
  slug: zestyai-property-risk-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/zestyai/well-known/zestyai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zestyai-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.zesty.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zesty.ai/
- group: design
  href: https://artifacts.apis.io/zestyai/lifecycle/zestyai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zestyai-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/zestyai/hosts/zestyai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zestyai-hosts.yml
- group: build
  href: https://artifacts.apis.io/zestyai/integrations/zestyai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zestyai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zestyai/vendors/zestyai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zestyai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://zesty.ai/resources/news
- group: auth
  href: https://artifacts.apis.io/zestyai/security/zestyai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zestyai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zestyai/security/zestyai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zestyai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zesty.ai/
- group: start
  title: ''
  type: Login
  url: https://zview.zesty.ai/
- group: company
  title: ''
  type: Blog
  url: https://zesty.ai/resources/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zesty.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zestyai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zesty-ai/
- group: other
  title: ''
  type: Venue
  url: https://equityzen.com/company/zestyai
created: '2026-12-02'
description: ZestyAI (zesty.ai) is a property risk analytics company serving property and casualty insurers. It applies AI, aerial and satellite imagery and climate data to produce property-level risk models for wildfire, hail, wind, severe storm, non-weather fire and water, plus property insights such as roof age, used by carriers for underwriting, rating, renewals, concentration risk and reinsurance. Its Z-VIEW web application and ZORRO Discover competitive and regulatory intelligence tool deliver these insights to insurance teams. Listed on secondary markets including EquityZen.
image: https://cdn.prod.website-files.com/6862e525b1748ae2b44662f9/691f878e78a02c14f7be6826_Smaller%20ZestyAI%20logo.png
layout: provider
modified: '2026-12-02'
name: ZestyAI
nav: Providers
network: true
overview: 'ZestyAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Property Risk, Artificial Intelligence, and Climate Risk.


  ZestyAI''s developer surface includes engineering blog and 16 more developer resources.'
plans:
- name: ZestyAI Plans Pricing
  plan_count: 0
  slug: zestyai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: ZestyAI Rate Limits
  slug: zestyai-rate-limits
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 16.6
      score: 11.7
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 19.0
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
    regime: Insurance
    regime_id: insurance
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZestyAI Domain Security
  slug: zestyai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ZestyAI Trust Center
  slug: zestyai-trust-center
  summary_line: SOC 2
slug: zestyai
tags:
- Company
- Insurance
- Property Risk
- Artificial Intelligence
- Climate Risk
- Underwriting
- Insurtech
website: https://zesty.ai/
---
