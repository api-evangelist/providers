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
- description: Quillen provides AI-powered social media reply generation and analytics via its platform.
  name: Quillen API
  slug: quillen-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/quillen-xyz/plans/quillen-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quillen-xyz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quillen-xyz/changelog/quillen-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quillen-xyz-changelog.yml
- group: agent
  href: https://artifacts.apis.io/quillen-xyz/llms/quillen-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quillen-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/quillen-xyz/hosts/quillen-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quillen-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/quillen-xyz/vendors/quillen-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quillen-xyz-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.quillen.xyz/signup
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.quillen.xyz/changelog
- group: auth
  href: https://artifacts.apis.io/quillen-xyz/security/quillen-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quillen-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quillen.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://www.quillen.xyz/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quillen.xyz/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.quillen.xyz/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quillen.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quillen.xyz/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.quillen.xyz/contact
coverage:
  checked: '2026-11-22'
  detail: Docs are served as a JavaScript‑rendered Next.js site, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.quillen.xyz/pricing
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Quillen offers an outbound social growth engine for X and LinkedIn that learns a user’s voice from their own posts and drafts replies for approval. It surfaces relevant conversations, scores buyer intent, and posts approved replies through the official X API and a third‑party LinkedIn provider. The service is aimed at founders, operators, and teams that need consistent, voice‑consistent engagement without manual drafting.
image: https://www.quillen.xyz/opengraph-image?69e80b1b50b98709
layout: provider
modified: '2026-11-22'
name: Quillen
nav: Providers
network: true
overview: 'Quillen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Growth, Outbound Outreach, Voice AI, LinkedIn, and X.


  Quillen''s developer surface includes changelog, signup flow, API reference, pricing, engineering blog, support, and 9 more developer resources.'
plans:
- name: Quillen Plans Pricing
  plan_count: 4
  slug: quillen-xyz-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 17.9
      score: 8.5
      weight: 0.15
    base: 23.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.02
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quillen Domain Security
  slug: quillen-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quillen-xyz
tags:
- Social Growth
- Outbound Outreach
- Voice AI
- LinkedIn
- X
- Audience Discovery
website: https://quillen.xyz/
---
