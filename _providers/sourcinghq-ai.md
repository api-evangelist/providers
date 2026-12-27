---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: API documentation is provided on the SourcingHQ site, but no machine-readable contract was found.
  name: SourcingHQ API
  slug: sourcinghq-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sourcinghq-ai/plans/sourcinghq-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sourcinghq-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sourcinghq-ai/changelog/sourcinghq-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sourcinghq-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/sourcinghq-ai/llms/sourcinghq-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sourcinghq-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sourcinghq-ai/hosts/sourcinghq-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sourcinghq-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sourcinghq-ai/vendors/sourcinghq-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sourcinghq-ai-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://sourcinghq.ai/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sourcinghq
- group: auth
  href: https://artifacts.apis.io/sourcinghq-ai/security/sourcinghq-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcinghq-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sourcinghq.ai
- group: docs
  title: ''
  type: Documentation
  url: https://sourcinghq.ai/tools/chatgpt-and-claude
- group: commercial
  title: ''
  type: Pricing
  url: https://sourcinghq.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sourcinghq.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sourcinghq.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://sourcinghq.ai/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://sourcinghq.ai/about
- group: start
  title: ''
  type: SignUp
  url: https://sourcinghq.ai/signup
coverage:
  checked: '2026-12-12'
  detail: Documentation pages are served as JavaScript-rendered HTML, preventing machine-readable extraction.
  evidence:
  - status: 200
    url: https://sourcinghq.ai/tools/chatgpt-and-claude
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-12'
description: SourcingHQ is an AI sourcing assistant and RFQ tool for businesses. It enables companies to send a single request to multiple suppliers, collect quotes via email, link, or WhatsApp, and compare them line‑by‑line in one place. Founded in 2026 and based in Pune, India, Sourcing HQ AI Pvt Ltd serves global customers, offering features such as reverse auctions, supplier list templates, and AI‑driven request generation. The platform aims to streamline procurement, reduce back‑and‑forth communication, and help buyers secure better pricing.
image: https://sourcinghq.ai/og-image-v4.png
layout: provider
modified: '2026-12-12'
name: SourcingHQ
nav: Providers
network: true
overview: 'SourcingHQ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Procurement, RFQ, and Sourcing.


  SourcingHQ''s developer surface includes changelog, documentation, pricing, support, getting-started guide, signup flow, and 10 more developer resources.'
plans:
- name: SourcingHQ Plans Pricing
  plan_count: 5
  slug: sourcinghq-ai-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 26.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SourcingHQ Domain Security
  slug: sourcinghq-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sourcinghq-ai
tags:
- Company
- Artificial Intelligence
- Procurement
- RFQ
- Sourcing
website: https://sourcinghq.ai
---
