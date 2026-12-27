---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Posh's customer-facing HTTP API, served from the same gateway that backs the Posh Portal. Posh describes it on its portal page as a "powerful API" that "automates custom reporting" and connects the po
  name: Posh Platform API
  slug: posh-platform-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/posh/plans/posh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/posh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/posh/rate-limits/posh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/posh-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.posh.ai/
- group: start
  title: ''
  type: SignUp
  url: https://www.posh.ai/demo
- group: start
  title: ''
  type: Login
  url: https://app.poshdevelopment.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.posh.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.posh.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/61eb2514f01c7b377af34831/622bb1c684167fcca5a82a3d_posh-terms-of-use.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.posh.ai/security-privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://poshtechnologies.statuspage.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.posh.ai/
- group: auth
  title: ''
  type: Security
  url: https://security.posh.ai/item/responsible-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/posh/conformance/posh-conformance.yml
  title: ''
  type: Compliance
  url: conformance/posh-conformance.yml
- group: design
  href: https://artifacts.apis.io/posh/conformance/posh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/posh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/posh/llms/posh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/posh-llms.txt
- group: design
  href: https://artifacts.apis.io/posh/lifecycle/posh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/posh-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/posh/security/posh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/posh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/posh/security/posh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/posh-domain-security.yml
- group: design
  href: https://artifacts.apis.io/posh/components/posh-components.yml
  title: ''
  type: Components
  url: components/posh-components.yml
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/posh_stock/
- group: commercial
  href: https://artifacts.apis.io/posh/terms/posh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/posh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/posh/privacy/posh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/posh-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/posh/eligibility/posh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/posh-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/posh/ai-preferences/posh-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/posh-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/posh/data-license/posh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/posh-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'Posh runs a real, live API gateway at api.poshdevelopment.com whose reference surface at /api-docs returns HTTP 403 with the body "RBAC: access denied", so the contract is readable only to an authenticated tenant of the Posh Portal — there is no public developer portal, docs host or spec anywhere on posh.ai or poshdevelopment.com.'
  evidence:
  - status: 403
    url: https://api.poshdevelopment.com/api-docs
  - status: 404
    url: https://api.poshdevelopment.com/api/v1
  - status: 404
    url: https://www.posh.ai/openapi.json
  - status: 200
    url: https://www.posh.ai/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-26'
description: Posh (Posh AI, legally Posh Technologies) is a Boston-headquartered, remote-first conversational and agentic AI company founded in 2018 by Karan Kashyap and Matt McEachern out of MIT's AI lab. Posh builds AI purpose-built for regulated financial institutions — banks and credit unions — combining voice, digital, knowledge and outreach agents on a single governed platform driven by its proprietary REALM reasoning engine and "Operating Procedures" that pair LLM flexibility with code-level policy control. Its product line spans a Voice Assistant for phone banking, a Digital Assistant for web and mobile chat, a Knowledge Assistant for employee search, Posh Answers for website search, Posh Outreach for proactive campaigns, Posh Simulator for role-play training and Posh CoachQA for quality assurance, all managed from the no-code Posh Portal. Posh reports 125+ financial-institution clients and 300+ deployments, and integrates with core banking and contact-center platforms including
  Symitar, Fiserv, Corelation, Jack Henry, NICE CXone, Genesys Cloud, RingCentral and Five9. Posh operates a private, customer-facing HTTP API behind its portal for custom reporting and system integration; that API's reference is not published publicly.
image: https://cdn.prod.website-files.com/633d9e1c482aac9825b27b50/69656b01d26df273a9279698_webclip.png
layout: provider
modified: '2026-08-26'
name: Posh
nav: Providers
network: true
overview: 'Posh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Conversational AI, AI Agents, Banking, and Credit Union.


  Posh''s developer surface includes signup flow, engineering blog, support, and 22 more developer resources.'
plans:
- name: Posh Plans Pricing
  plan_count: 0
  slug: posh-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Posh Rate Limits
  slug: posh-rate-limits
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 20.4
      score: 27.2
      weight: 0.15
    base: 27.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.4
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: UK
      standard: uk-gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 3
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/posh/posh-2026-09-02T151830.png
security:
- kind: authentication
  name: Posh Authentication
  slug: posh-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Posh Domain Security
  slug: posh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Posh Vulnerability Disclosure
  slug: posh-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Posh Trust Center
  slug: posh-trust-center
  summary_line: SOC 2 Type II, SOC 3, CSA STAR, CSA AI Trustworthy Pledge
slug: posh
tags:
- Artificial Intelligence
- Conversational AI
- AI Agents
- Banking
- Credit Union
- Financial Services
- Customer Service
- Contact Center
- Voice
- Chatbots
- Knowledge Management
- RegTech
website: https://www.posh.ai/
---
