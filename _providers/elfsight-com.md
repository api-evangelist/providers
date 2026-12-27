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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Elfsight provides a widget platform; the developer portal lists integration guides but no machine‑readable API contract was found.
  name: Elfsight API
  slug: elfsight-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/elfsight-com/plans/elfsight-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elfsight-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/elfsight-com/llms/elfsight-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elfsight-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/elfsight-com/well-known/elfsight-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elfsight-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/elfsight-com/hosts/elfsight-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elfsight-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/elfsight-com/vendors/elfsight-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elfsight-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/elfsight-com/packages/elfsight-com-packages.yml
  title: ''
  type: SDKs
  url: packages/elfsight-com-packages.yml
- group: build
  href: https://artifacts.apis.io/elfsight-com/packages/elfsight-com-packages.yml
  title: ''
  type: Packages
  url: packages/elfsight-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://elfsight.com/ai-chatbot-widget/integrations/webhooks/
- group: start
  title: ''
  type: Login
  url: https://dash.elfsight.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://elfsight.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/discourse/discourse-mcp#quick-start-release
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elfsight
- group: auth
  href: https://artifacts.apis.io/elfsight-com/security/elfsight-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elfsight-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elfsight.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.elfsight.com/
- group: company
  title: ''
  type: Blog
  url: https://elfsight.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://elfsight.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elfsight.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elfsight.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://help.elfsight.com/
coverage:
  checked: '2026-11-06'
  detail: Developer portal provides guides but no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec was discoverable.
  evidence:
  - status: 200
    url: https://elfsight.com/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Elfsight is a no‑code platform offering over 90 website widgets that help businesses grow, engage visitors, and increase conversions. Trusted by more than 3 million users worldwide, the European‑based company provides tools for reviews, social feeds, forms, chats, e‑commerce, and more, all without coding. Their mission is to simplify online growth for small shops to global enterprises, delivering fast, reliable widget solutions through a SaaS model.
image: https://elfsight.com/wp-content/uploads/2021/09/schema-facebook-feed-repost-2.jpg
layout: provider
modified: '2026-11-06'
name: Elfsight
nav: Providers
network: true
overview: 'Elfsight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Widgets, No-Code, Social Media, Reviews, and E-Commerce.


  Elfsight''s developer surface includes getting-started guide, documentation, engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: Elfsight Plans Pricing
  plan_count: 3
  slug: elfsight-com-plans-pricing
random_paper: 18
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 29.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.34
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
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elfsight Domain Security
  slug: elfsight-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: elfsight-com
tags:
- Widgets
- No-Code
- Social Media
- Reviews
- E-Commerce
- Chat
- Forms
website: https://elfsight.com/
---
