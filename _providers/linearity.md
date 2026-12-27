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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/linearity/plans/linearity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linearity-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.linearity.io/
- group: company
  title: ''
  type: Blog
  url: https://www.linearity.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.linearity.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.linearity.io/download/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linearity.io/policies/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linearity.io/policies/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.linearity.io/contact-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.linearity.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://support.linearity.io/docs
- group: start
  title: Linearity Academy
  type: GettingStarted
  url: https://www.linearity.io/academy/
- group: operate
  title: ''
  type: Community
  url: https://www.linearity.io/community/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.linearity.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.linearity.io/whats-new/
- group: operate
  href: https://artifacts.apis.io/linearity/changelog/linearity-changelog.yml
  title: Linearity release notes (captured)
  type: ChangeLog
  url: changelog/linearity-changelog.yml
- group: design
  href: https://artifacts.apis.io/linearity/lifecycle/linearity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linearity-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/linearity/llms/linearity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linearity-llms.txt
- group: auth
  href: https://artifacts.apis.io/linearity/security/linearity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linearity-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/linearity/terms/linearity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linearity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linearity/privacy/linearity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linearity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linearity/eligibility/linearity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linearity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/linearity/ai-preferences/linearity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/linearity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/linearity/data-license/linearity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linearity-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.linearity.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://linearity.io/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Linearity GmbH is a Berlin-based design-technology company building AI-assisted design and animation software for individuals, marketing teams, and enterprises. Its two flagship products are Linearity Curve, a professional vector design and graphic art tool formerly released as Vectornator, and Linearity Move, an animation tool that turns static designs into motion graphics with Auto-Animate and keyframe control. The platform adds an AI Design Generator that produces entire marketing campaigns, social posts, ads, and templates from a text prompt as fully editable vector files rather than flat images, along with an AI Vector Generator, Auto-Resize for adapting assets across channels, brand-kit management, and collaborative team workspaces with role-based permissions. Products ship on macOS and iOS with a web workspace. Linearity publishes no public HTTP API, developer portal, or SDKs as of July 2026; it does publish an llms.txt, dated release notes, a help center, and a public
  status page.
image: https://a.storyblok.com/f/197805/1200x630/85c30905d6/img.jpg
layout: provider
modified: '2026-07-19'
name: Linearity
nav: Providers
network: true
overview: 'Linearity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design Tech, Graphic Design, Vector Graphics, and Animation.


  Linearity''s developer surface includes engineering blog, pricing, signup flow, support, documentation, getting-started guide, changelog, and 18 more developer resources.'
plans:
- name: Linearity Plans Pricing
  plan_count: 8
  slug: linearity-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 29.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.63
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 55.4
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 28.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linearity/linearity-2026-07-25T225242.png
security:
- kind: domain-security
  name: Linearity Domain Security
  slug: linearity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: linearity
tags:
- Company
- Design Tech
- Graphic Design
- Vector Graphics
- Animation
- Motion Graphics
- Artificial Intelligence
- Creative Tools
- Software-as-a-Service
website: https://www.linearity.io/
---
