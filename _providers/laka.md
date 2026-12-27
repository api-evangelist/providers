---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api-gb.app.laka.co
  baseurl_source: declared
  description: The accounts API from Laka — 6 operation(s) for accounts.
  name: Laka Accounts API
  slug: laka-accounts-api
- baseURL: https://api-gb.app.laka.co
  baseurl_source: declared
  description: Claims API
  name: Laka Claims API
  slug: laka-claims-api
- baseURL: https://api-gb.app.laka.co
  baseurl_source: declared
  description: The deeplinks API from Laka — 1 operation(s) for deeplinks.
  name: Laka Deeplinks API
  slug: laka-deeplinks-api
- baseURL: https://api-gb.app.laka.co
  baseurl_source: declared
  description: The fleets API from Laka — 1 operation(s) for fleets.
  name: Laka Fleets API
  slug: laka-fleets-api
- baseURL: https://api-gb.app.laka.co
  baseurl_source: declared
  description: The policies API from Laka — 14 operation(s) for policies.
  name: Laka Policies API
  slug: laka-policies-api
- baseURL: https://api-gb.app.laka.co
  baseurl_source: declared
  description: The quote service gets quotes.
  name: Laka Quote API
  slug: laka-quote-api
- baseURL: https://api-gb.app.laka.co
  baseurl_source: declared
  description: The quotes API from Laka — 1 operation(s) for quotes.
  name: Laka Quotes API
  slug: laka-quotes-api
- baseURL: https://api-gb.app.laka.co
  baseurl_source: declared
  description: The reporting API from Laka — 3 operation(s) for reporting.
  name: Laka Reporting API
  slug: laka-reporting-api
- baseURL: https://api-gb.app.laka.co
  baseurl_source: declared
  description: The tasks API from Laka — 1 operation(s) for tasks.
  name: Laka Tasks API
  slug: laka-tasks-api
artifact_total: 25
collections:
- collection_type: open
  name: Laka accounts API
  slug: open-laka-accounts-api
- collection_type: open
  name: Laka accounts claims API
  slug: open-laka-claims-api
- collection_type: open
  name: Laka accounts deeplinks API
  slug: open-laka-deeplinks-api
- collection_type: open
  name: Laka accounts fleets API
  slug: open-laka-fleets-api
- collection_type: open
  name: Laka accounts policies API
  slug: open-laka-policies-api
- collection_type: open
  name: Laka accounts quote API
  slug: open-laka-quote-api
- collection_type: open
  name: Laka accounts quotes API
  slug: open-laka-quotes-api
- collection_type: open
  name: Laka accounts reporting API
  slug: open-laka-reporting-api
- collection_type: open
  name: Laka accounts tasks API
  slug: open-laka-tasks-api
common:
- group: other
  href: https://artifacts.apis.io/laka/capabilities/laka-capability-edges.yml
  title: Laka Business Capability Map
  type: CapabilityMap
  url: capabilities/laka-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/laka/security/laka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laka-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/laka/authentication/laka-authentication.yml
  title: ''
  type: Authentication
  url: authentication/laka-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://laka.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.laka.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.laka.co/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.laka.co/reference/policycontroller_getpolicies
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.laka.co/docs/introduction
- group: start
  title: ''
  type: SignUp
  url: https://docs.laka.co/docs/request-access
- group: operate
  title: ''
  type: Support
  url: https://docs.laka.co/docs/request-access
- group: company
  title: ''
  type: Blog
  url: https://laka.co/gb/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://laka.co/gb/blog/feed
- group: commercial
  title: ''
  type: TermsOfService
  url: https://laka.co/gb/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://laka.co/gb/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.laka.co
- group: other
  title: ''
  type: Glossary
  url: https://docs.laka.co/docs/glossary
- group: agent
  href: https://artifacts.apis.io/laka/llms/laka-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laka-llms.txt
- group: design
  href: https://artifacts.apis.io/laka/lifecycle/laka-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/laka-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/laka/conventions/laka-conventions.yml
  title: ''
  type: Conventions
  url: conventions/laka-conventions.yml
- group: design
  href: https://artifacts.apis.io/laka/errors/laka-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/laka-problem-types.yml
- group: design
  href: https://artifacts.apis.io/laka/data-model/laka-data-model.yml
  title: ''
  type: DataModel
  url: data-model/laka-data-model.yml
- group: design
  href: https://artifacts.apis.io/laka/conformance/laka-conformance.yml
  title: ''
  type: Conformance
  url: conformance/laka-conformance.yml
- group: start
  href: https://artifacts.apis.io/laka/sandbox/laka-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/laka-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/laka/mcp/laka-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/laka-mcp.yml
- group: agent
  href: https://artifacts.apis.io/laka/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/laka/overlays/laka-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/laka-platform-overlay.yaml
- group: other
  href: https://artifacts.apis.io/laka/overlays/laka-quote-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/laka-quote-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/laka/terms/laka-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/laka-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/laka/privacy/laka-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/laka-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/laka/eligibility/laka-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/laka-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/laka/ai-preferences/laka-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/laka-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/laka/data-license/laka-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/laka-data-license.yml
created: '2026-07-17'
description: 'Laka is a European InsurTech with deep micro-mobility expertise, insuring bikes, e-bikes, e-scooters and cycling gear against theft, accidental damage and loss, and providing riders and businesses with liability and personal accident cover. Laka exposes two partner-facing APIs. The Quote API is a lightweight integration for Introducer partners — retailers, e-commerce stores, bike brands and online communities — that returns pricing to riders, shares rider information to pre-fill onboarding, hands customers directly into Laka onboarding, and checks whether a rider has taken out cover. The Platform API supports Group partnerships where Laka issues the partner a Group policy whose benefits are extended to the partner''s members: partners can list policies, add and remove beneficiaries, manage products and documents, and create, submit and track claims. Both APIs run as regional instances across the UK (gb) and EU (nl), are secured with API keys, and require x-api-region and x-api-language
  headers so the insured party is attributed to the correct regulatory region.'
image: https://laka.co/favicon.ico
layout: provider
modified: '2026-07-19'
name: Laka
nav: Providers
network: true
overview: 'Laka publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Claims API, Deeplinks API, and 6 more. Tagged areas include Company, Insurance, Insurtech, Cycling, and Micromobility.


  The Laka catalog on APIs.io includes 1 Spectral governance ruleset.


  Laka''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 25 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Laka API Rules
  rule_count: 55
  severity_counts:
    error: 40
    hint: 0
    info: 7
    warn: 8
  slug: laka-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.25
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 18.2
    contract_quality: 51.7
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 44.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/laka/laka-2026-07-25T224431.png
security:
- kind: authentication
  name: Laka Authentication
  slug: laka-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Laka Domain Security
  slug: laka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: laka-file-a-claim
  slug: laka-file-a-claim
  url: https://artifacts.apis.io/laka/skills/laka-file-a-claim.md
- name: laka-onboard-beneficiary
  slug: laka-onboard-beneficiary
  url: https://artifacts.apis.io/laka/skills/laka-onboard-beneficiary.md
- name: laka-quote-a-rider
  slug: laka-quote-a-rider
  url: https://artifacts.apis.io/laka/skills/laka-quote-a-rider.md
- name: laka-reporting-sync
  slug: laka-reporting-sync
  url: https://artifacts.apis.io/laka/skills/laka-reporting-sync.md
slug: laka
tags:
- Company
- Insurance
- Insurtech
- Cycling
- Micromobility
- Bicycle Insurance
- Claims
- Policies
- Quotes
- Embedded Insurance
- Europe
website: https://laka.co
---
