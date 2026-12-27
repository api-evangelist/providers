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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read Google Search Console and GA4 data for the connected account.
  name: GSC Wizard REST API
  slug: gsc-wizard-rest-api
- baseURL: https://mcp.gscwizard.com/v1
  baseurl_source: declared
  description: Read Google Search Console and GA4 data for the connected account. Authenticate with a `gscw_live_...` API key from the GSC Wizard app (Account -> API keys) as a Bearer token. Curated GET resource rou
  name: GSC Wizard REST API API
  slug: gsc-wizard-rest-api-api
artifact_total: 8
asyncapis:
- description: ''
  name: Gscwizard Com Webhooks
  slug: gscwizard-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/gscwizard-com/rules/gscwizard-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gscwizard-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gscwizard-com/json-ld/gscwizard-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gscwizard-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gscwizard-com/vocabulary/gscwizard-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gscwizard-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gscwizard-com/conformance/gscwizard-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gscwizard-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/gscwizard-com/plans/gscwizard-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gscwizard-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gscwizard-com/asyncapi/gscwizard-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gscwizard-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gscwizard-com/data-model/gscwizard-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gscwizard-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gscwizard-com/authentication/gscwizard-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gscwizard-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/gscwizard-com/errors/gscwizard-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gscwizard-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/gscwizard-com/llms/gscwizard-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gscwizard-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gscwizard-com/well-known/gscwizard-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gscwizard-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gscwizard-com/hosts/gscwizard-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gscwizard-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gscwizard-com/vendors/gscwizard-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gscwizard-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://tool.gscwizard.com/auth/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gscwizard.com/docs/mcp-and-chatgpt.html
- group: auth
  href: https://artifacts.apis.io/gscwizard-com/security/gscwizard-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gscwizard-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gscwizard.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gscwizard.com/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.gscwizard.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gscwizard.com/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gscwizard.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gscwizard.com/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gscwizard.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gscwizard.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.gscwizard.com/.well-known/agent-skills/index.json
created: '2026-11-10'
description: GSC Wizard provides powerful SEO analytics, forecasting, and content optimization tools built on Google Search Console data, with integrated Google Analytics 4 reports. The platform offers comprehensive FAQs covering indexing, CTR, keyword research, Core Web Vitals, and more, helping marketers and analysts turn search console data into growth insights.
image: https://www.gscwizard.com/img/og/index.jpg
jsonld:
- class_count: 1
  name: Gscwizard Com Context
  property_count: 1
  slug: gscwizard-com-context
layout: provider
modified: '2026-11-10'
name: GSC Wizard
nav: Providers
network: true
overview: 'GSC Wizard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including REST API API, and 1 more. Tagged areas include SEO, Analytics, Data, Growth, and Marketing.


  The GSC Wizard catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GSC Wizard''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, and 20 more developer resources.'
plans:
- name: GSC Wizard Plans Pricing
  plan_count: 4
  slug: gscwizard-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: GSC Wizard API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 5
  slug: gscwizard-com-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 45.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.04
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 45.5
    developer_ergonomics: 45.8
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/gscwizard-com/gscwizard-com-2026-12-08T213501.png
security:
- kind: authentication
  name: GSC Wizard Authentication
  slug: gscwizard-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: GSC Wizard Domain Security
  slug: gscwizard-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gscwizard-com
tags:
- SEO
- Analytics
- Data
- Growth
- Marketing
website: https://www.gscwizard.com/
---
