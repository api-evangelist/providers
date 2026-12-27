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
api_count: 0
artifact_total: 2
common:
- group: other
  title: ''
  type: Leadership
  url: https://blaze.today/tags/management/
- group: docs
  title: ''
  type: APIReference
  url: https://blaze.today/formulas/reference/
- group: commercial
  href: https://artifacts.apis.io/text-blaze/plans/text-blaze-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/text-blaze-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/text-blaze/conformance/text-blaze-conformance.yml
  title: ''
  type: Conformance
  url: conformance/text-blaze-conformance.yml
- group: agent
  href: https://artifacts.apis.io/text-blaze/llms/text-blaze-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/text-blaze-llms.txt
- group: other
  href: https://artifacts.apis.io/text-blaze/hosts/text-blaze-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/text-blaze-hosts.yml
- group: build
  href: https://artifacts.apis.io/text-blaze/integrations/text-blaze-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/text-blaze-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/text-blaze/security/text-blaze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/text-blaze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blaze.today/
- group: docs
  title: ''
  type: Documentation
  url: https://blaze.today/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://blaze.today/guides/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://blaze.today/plans/
- group: company
  title: ''
  type: Blog
  url: https://blaze.today/blog/
- group: operate
  title: ''
  type: Support
  url: https://community.blaze.today/
- group: operate
  title: ''
  type: FAQ
  url: https://blaze.today/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blaze.today/termsofservice.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blaze.today/privacypolicy.html
- group: start
  title: ''
  type: Login
  url: https://dashboard.blaze.today/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC_0WgZe1x4uy74plhobv8Fg
- group: build
  title: ''
  type: Integrations
  url: https://blaze.today/guides/connect-other-apps/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://blaze.today/privacypolicy.html
- group: other
  title: ''
  type: DataResidency
  url: https://blaze.today/hipaa/
coverage:
  checked: '2026-12-24'
  detail: 'Text Blaze ships a snippet/template browser extension and desktop apps with no public API of its own: its docs at blaze.today/docs/ cover only snippet commands ({urlload}, {urlsend}, {tool}) that call other apps'' APIs and MCP servers, and /api/ and /developers/ return 404.'
  evidence:
  - status: 200
    url: https://blaze.today/docs/
  - status: 200
    url: https://blaze.today/guides/connect-other-apps/
  - status: 404
    url: https://blaze.today/api/
  - status: 404
    url: https://blaze.today/developers/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Text Blaze is a Y Combinator-backed productivity company whose Chrome extension, Windows app and macOS app let individuals and teams create and share text snippets and templates with dynamic forms, formulas, conditional rules and in-page automation (Autopilot), plus the AI Blaze writing assistant and Data Blaze tables. It does not publish a public API of its own; instead it is an API consumer, letting snippets call other apps' web APIs through the {urlload} and {urlsend} commands and partner MCP servers through the beta {tool} command.
image: https://blaze.today/images/feature-landingpage.gif
layout: provider
modified: '2026-12-24'
name: Text Blaze
nav: Providers
network: true
overview: 'Text Blaze is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Snippets, Templates, Productivity, Chrome Extension, and Automation.


  Text Blaze''s developer surface includes API reference, documentation, getting-started guide, pricing, engineering blog, support, FAQ, and 15 more developer resources.'
plans:
- name: Text Blaze Plans Pricing
  plan_count: 4
  slug: text-blaze-plans-pricing
random_paper: 24
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 27.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Text Blaze Domain Security
  slug: text-blaze-domain-security
  summary_line: TLSv1.3 · DMARC
slug: text-blaze
tags:
- Snippets
- Templates
- Productivity
- Chrome Extension
- Automation
- Team Collaboration
- Text Expansion
- MCP client
website: https://blaze.today/
---
