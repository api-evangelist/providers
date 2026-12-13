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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: TrueCal provides an AI‑enhanced calorie tracking platform with endpoints for food logging, nutrition analysis, and integration with ChatGPT as described in the Getting Started guide.
  name: TrueCal API
  slug: truecal-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/truecal-com/plans/truecal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truecal-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/truecal-com/cli/truecal-com-cli.yml
  title: ''
  type: CLI
  url: cli/truecal-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/truecal-com/llms/truecal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truecal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/truecal-com/hosts/truecal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truecal-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://truecal.com/help
- group: company
  title: ''
  type: Newsroom
  url: https://truecal.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://truecal.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://truecal.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://truecal.com/changelog
- group: auth
  href: https://artifacts.apis.io/truecal-com/security/truecal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truecal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truecal.com/
- group: company
  title: ''
  type: About
  url: https://truecal.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://truecal.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truecal.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truecal.com/terms
coverage:
  checked: '2026-11-27'
  detail: The provider's documentation pages are public but no OpenAPI, GraphQL, or AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://truecal.com/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: TrueCal provides an AI‑enhanced calorie tracking platform that simplifies food logging for users on iPhone, Android, and web. It aggregates USDA and brand food data, offers automatic macro calculations, and includes premium features such as detailed nutrition insights, custom meal planning, and integration with ChatGPT for conversational logging. The service emphasizes privacy, never selling user data, and offers a free tier with optional Pro subscription for advanced analytics and personalized recommendations.
image: https://truecal.com/marketing/og-image.png
layout: provider
modified: '2026-11-27'
name: TrueCal
nav: Providers
network: true
overview: 'TrueCal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Nutrition, Artificial Intelligence, and Mobile.


  TrueCal''s developer surface includes CLI, support, getting-started guide, documentation, changelog, pricing, and 9 more developer resources.'
plans:
- name: TrueCal Plans Pricing
  plan_count: 2
  slug: truecal-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 12.1
      score: 5.9
      weight: 0.15
    base: 23.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 22.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrueCal Domain Security
  slug: truecal-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: truecal-com
tags:
- Company
- Health
- Nutrition
- Artificial Intelligence
- Mobile
- Web
website: https://truecal.com/
---
