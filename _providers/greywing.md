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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/greywing/integrations/greywing-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/greywing-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/greywing/lifecycle/greywing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/greywing-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/greywing/llms/greywing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greywing-llms.txt
- group: other
  href: https://artifacts.apis.io/greywing/hosts/greywing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greywing-hosts.yml
- group: other
  href: https://artifacts.apis.io/greywing/vendors/greywing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greywing-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.grey-wing.com/guides
- group: company
  title: ''
  type: Website
  url: https://www.grey-wing.com/
- group: auth
  href: https://artifacts.apis.io/greywing/security/greywing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greywing-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.grey-wing.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.grey-wing.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://dashboard.grey-wing.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grey-wing.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grey-wing.com/privacy-policy
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://www.grey-wing.com/service-level-agreement
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/greywing/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC8bd9s05X1DTqLrgX8UnjIQ
created: '2026-12-16'
description: Greywing (Greywing Pte Ltd., Singapore) builds maritime AI software for ship managers and operators. Its Proteus copilot lets crewing, commercial, chartering and technical teams talk to their maritime data - manuals, crew records, flights, visa requirements, VMS and market data - and its crew change product plans crew changes, marine airfare and travel, with vessel tracking, bunker and voyage estimates, and exports to Microsoft tools and Power BI. Backed by Y Combinator. No public developer API is advertised on its site.
image: https://www.grey-wing.com/opengraph-image-12jlf3?80c485812f4ee1e4
layout: provider
modified: '2026-12-16'
name: Greywing
nav: Providers
network: true
overview: 'Greywing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Maritime, Shipping, Crew Management, and Artificial Intelligence.


  Greywing''s developer surface includes documentation, engineering blog, support, YouTube channel, and 12 more developer resources.'
plans:
- name: Greywing Plans Pricing
  plan_count: 0
  slug: greywing-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Greywing Rate Limits
  slug: greywing-rate-limits
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.06
      facet: regulatory
      mean: 17.9
      score: 10.8
      weight: 0.15
    base: 14.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Greywing Domain Security
  slug: greywing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: greywing
tags:
- Company
- Maritime
- Shipping
- Crew Management
- Artificial Intelligence
- Generative AI
- Logistics
website: https://www.grey-wing.com/
---
