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
  band: agent-ready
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.web2labs.com
  baseurl_source: declared
  description: Web2Labs Studio API API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Web2Labs Studio API API
  slug: web2labs-com-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/web2labs-com/plans/web2labs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/web2labs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/web2labs-com/rules/web2labs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/web2labs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/web2labs-com/vocabulary/web2labs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/web2labs-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/web2labs-com/security/web2labs-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/web2labs-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/web2labs-com/conformance/web2labs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/web2labs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/web2labs-com/llms/web2labs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/web2labs-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/web2labs-com/well-known/web2labs-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/web2labs-com-security.txt
- group: agent
  href: https://artifacts.apis.io/web2labs-com/well-known/web2labs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/web2labs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/web2labs-com/hosts/web2labs-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/web2labs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/web2labs-com/vendors/web2labs-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/web2labs-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/web2labs-com/packages/web2labs-com-packages.yml
  title: ''
  type: SDKs
  url: packages/web2labs-com-packages.yml
- group: build
  href: https://artifacts.apis.io/web2labs-com/packages/web2labs-com-packages.yml
  title: ''
  type: Packages
  url: packages/web2labs-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.web2labs.com/status
- group: operate
  title: ''
  type: Roadmap
  url: https://www.web2labs.com/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://www.web2labs.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Web2Labs
- group: auth
  href: https://artifacts.apis.io/web2labs-com/security/web2labs-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/web2labs-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/web2labs-com/security/web2labs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/web2labs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.web2labs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.web2labs.com/docs-api
- group: docs
  title: ''
  type: APIReference
  url: https://www.web2labs.com/api/v1/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.web2labs.com/docs-api#quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.web2labs.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.web2labs.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.web2labs.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.web2labs.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.web2labs.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.web2labs.com/mcp
  - status: 403
    url: https://api.web2labs.com/api/mcp
  - status: 200
    url: https://www.web2labs.com/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Web2Labs Studio provides a suite of video tools designed for YouTubers and social media creators. Their Studio API enables developers to automate clip workflows by uploading spoken recordings, checking job availability, receiving completion webhooks, and fetching generated clips. The platform offers quickstart guides, pricing plans, and extensive documentation to help integrate video automation into content creation pipelines.
image: https://www.web2labs.com/assets/homepage/web2labs-creators.jpg
layout: provider
modified: '2026-12-23'
name: Web2Labs Studio API
nav: Providers
network: true
overview: 'Web2Labs Studio API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Automation, and Content Creation.


  The Web2Labs Studio API catalog on APIs.io includes 1 Spectral governance ruleset.


  Web2Labs Studio API''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: Web2Labs Studio API Plans Pricing
  plan_count: 4
  slug: web2labs-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Web2Labs Studio API API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: web2labs-com-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 36.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.16
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 41.9
    discoverability: 76.8
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Web2Labs Studio API Domain Security
  slug: web2labs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Web2Labs Studio API Vulnerability Disclosure
  slug: web2labs-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: web2labs-com
tags:
- Company
- Video
- Automation
- Content Creation
website: https://www.web2labs.com/
---
