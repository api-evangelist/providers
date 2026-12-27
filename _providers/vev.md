---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Vev REST API (api.vev.design) for API-key introspection and platform integration, authenticated with an x-vev-key header. Complemented by a publish webhook and a React component SDK/CLI toolchain.
  name: Vev API
  slug: vev-api
artifact_total: 7
asyncapis:
- description: ''
  name: Vev Webhooks
  slug: vev-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/vev/plans/vev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vev-plans-pricing.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.vev.design/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vev.design/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.vev.design/api/auth
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.vev.design/cli/getting-started
- group: auth
  href: https://artifacts.apis.io/vev/authentication/vev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vev-authentication.yml
- group: design
  href: https://artifacts.apis.io/vev/asyncapi/vev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vev-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/vev/llms/vev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vev-llms.txt
- group: build
  href: https://artifacts.apis.io/vev/packages/vev-packages.yml
  title: ''
  type: Packages
  url: packages/vev-packages.yml
- group: build
  href: https://artifacts.apis.io/vev/packages/vev-packages.yml
  title: ''
  type: SDKs
  url: packages/vev-packages.yml
- group: build
  href: https://artifacts.apis.io/vev/cli/vev-cli.yml
  title: ''
  type: CLI
  url: cli/vev-cli.yml
- group: design
  href: https://artifacts.apis.io/vev/components/vev-components.yml
  title: ''
  type: Components
  url: components/vev-components.yml
- group: agent
  href: https://artifacts.apis.io/vev/well-known/vev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vev-well-known.yml
- group: auth
  href: https://artifacts.apis.io/vev/well-known/vev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vev-security.txt
- group: auth
  href: https://artifacts.apis.io/vev/security/vev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vev-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.vev.design/security/responsible-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/vev/security/vev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vev-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.vev.design/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vev.design/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vev-design
- group: operate
  title: ''
  type: Support
  url: https://help.vev.design/
- group: company
  title: ''
  type: Blog
  url: https://www.vev.design/blog/
- group: build
  title: ''
  type: Integrations
  url: https://www.vev.design/features/integrations/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vev.design/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://editor.vev.design/signup
- group: start
  title: ''
  type: Login
  url: https://editor.vev.design/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vev.design/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vev.design/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.vev.design/
- group: commercial
  href: https://artifacts.apis.io/vev/terms/vev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vev/privacy/vev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vev/compliance/vev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vev-compliance.yml
- group: other
  href: https://artifacts.apis.io/vev/eligibility/vev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vev-eligibility.yml
created: '2026-07-17'
description: 'Vev is a no-code web design and publishing platform for enterprise teams, letting designers and marketers build interactive content, landing pages, and high-performing marketing materials in a visual Design Editor (trusted by brands like Experian and Pfizer). Its developer surface extends the platform with code: a REST API at api.vev.design authenticated with an x-vev-key API key, a publish webhook that delivers server-rendered HTML/CSS/JS to your own host on every publish, a React component SDK (@vev/react + registerVevComponent) for building custom drag-and-drop widgets, a CLI (@vev/cli) for local development and deployment, and CMS integration via client-side or server-side (Mustache) rendering.'
finops:
- has_sources: true
  method: derived
  name: Vev Finops
  primary_unit: ''
  service_category: ''
  slug: vev-finops
  template: true
image: https://cdn.vev.design/cdn-cgi/image/f=auto,q=82,h=628,w=1200,fit=crop/private/FExxUXqHHsQUqBgoOFYgE0rdnoq2/image/W78KT_O5Pd_2k5o5u.png
layout: provider
modified: '2026-07-21'
name: Vev
nav: Providers
network: true
overview: 'Vev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design Tech, No-Code, Web Design, and CMS.


  The Vev catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Vev''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, support, engineering blog, and 26 more developer resources.'
plans:
- name: Vev Plans Pricing
  plan_count: 4
  slug: vev-plans-pricing
random_paper: 17
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 15.1
      score: 28.5
      weight: 0.15
    base: 45.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.62
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 47.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vev/vev-2026-08-17T082739.png
security:
- kind: authentication
  name: Vev Authentication
  slug: vev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Vev Domain Security
  slug: vev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vev Vulnerability Disclosure
  slug: vev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vev
tags:
- Company
- Design Tech
- No-Code
- Web Design
- CMS
- Website Builder
- Webhook
- React Components
- Developer Tools
website: https://www.vev.design/
---
