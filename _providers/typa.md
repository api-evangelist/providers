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
- group: commercial
  href: https://artifacts.apis.io/typa/plans/typa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/typa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/typa/changelog/typa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/typa-changelog.yml
- group: agent
  href: https://artifacts.apis.io/typa/llms/typa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typa-llms.txt
- group: other
  href: https://artifacts.apis.io/typa/hosts/typa-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/typa-hosts.yml
- group: build
  href: https://artifacts.apis.io/typa/integrations/typa-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/typa-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/typa/vendors/typa-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/typa-vendors.yml
- group: auth
  href: https://artifacts.apis.io/typa/security/typa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.typa.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.typa.ai/docs/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.typa.ai/docs/quick-start
- group: operate
  title: ''
  type: Support
  url: https://help.typa.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.typa.ai/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.typa.ai/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.typa.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://accounts.typa.ai/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.typa.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.typa.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.typa.ai/privacy
created: '2026-12-24'
description: Typa is an AI content engine and ghostwriter from Weavel, Inc. (Y Combinator) that drafts, schedules and publishes social posts for creators, companies and agencies in each brand's own voice. Users reach the Typa Agent through the web app, iMessage, Slack or a voice call; it maintains a knowledge base, brand voice and content strategy, and publishes to LinkedIn, X and Bluesky through those platforms' official APIs. Typa does not publish a public developer API; its settings documentation lists API access as coming soon.
image: https://www.typa.ai/og-image.png
layout: provider
modified: '2026-12-24'
name: Typa
nav: Providers
network: true
overview: 'Typa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Content Marketing, Social Media, and Ghostwriting.


  Typa''s developer surface includes changelog, documentation, getting-started guide, support, pricing, signup flow, and 12 more developer resources.'
plans:
- name: Typa Plans Pricing
  plan_count: 3
  slug: typa-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Typa Rate Limits
  slug: typa-rate-limits
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 25.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Typa Domain Security
  slug: typa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: typa
tags:
- Company
- Artificial Intelligence
- Content Marketing
- Social Media
- Ghostwriting
- Scheduling
- LinkedIn
website: https://www.typa.ai/
---
