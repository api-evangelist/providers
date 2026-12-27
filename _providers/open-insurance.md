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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open Agentic Access
  operation_count: 1
  slug: open-insurance-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Open's browser JavaScript library for embedding insurance into a partner's web app. Documented methods are opensdk.quote.load, opensdk.quote.prepare, opensdk.quote.portal, opensdk.quote.status, opensd
  name: Open.js Embedded Insurance SDK
  slug: open-js-embedded-insurance-sdk
- baseURL: https://api.beopen.com
  baseurl_source: declared
  description: The Policy API from Open — 1 operation(s) for policy.
  name: Open Policy API
  slug: open-insurance-policy-api
artifact_total: 9
collections:
- collection_type: open
  name: Open Insurance API
  slug: open-open-insurance-certificate-of-currency
common:
- group: other
  href: https://artifacts.apis.io/open-insurance/capabilities/open-insurance-capability-edges.yml
  title: Open Business Capability Map
  type: CapabilityMap
  url: capabilities/open-insurance-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/open-insurance/overlays/open-insurance-certificate-of-currency-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/open-insurance-certificate-of-currency-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/open-insurance/security/open-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-insurance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/open-insurance/agentic-access/open-insurance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-insurance-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.beopen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.beopen.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developers.beopen.com/reference
- group: auth
  title: ''
  type: Authentication
  url: https://developers.beopen.com/docs/keys
- group: design
  title: ''
  type: ErrorCodes
  url: https://developers.beopen.com/docs/errors
- group: operate
  title: ''
  type: Status
  url: https://developers.beopen.com/docs/check-service-status
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developers.beopen.com/llms.txt
- group: start
  title: ''
  type: Portal
  url: https://insurance.beopen.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.beopen.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beopen.com/terms/australia
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/beopen
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.beopen.com/docs/welcome
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.beopen.com/docs/using-openjs
- group: operate
  title: ''
  type: Support
  url: https://www.beopen.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.beopen.com/research
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beopen.com/terms/australia
- group: start
  title: ''
  type: Login
  url: https://insurance.beopen.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://developers.beopen.com/docs/check-service-status
- group: auth
  title: ''
  type: Compliance
  url: https://www.beopen.com/terms/australia
- group: auth
  href: https://artifacts.apis.io/open-insurance/authentication/open-insurance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-insurance-authentication.yml
- group: design
  href: https://artifacts.apis.io/open-insurance/conventions/open-insurance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/open-insurance-conventions.yml
- group: design
  href: https://artifacts.apis.io/open-insurance/errors/open-insurance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/open-insurance-problem-types.yml
- group: build
  href: https://artifacts.apis.io/open-insurance/errors/open-insurance-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/open-insurance-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/open-insurance/lifecycle/open-insurance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/open-insurance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/open-insurance/conformance/open-insurance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-insurance-conformance.yml
- group: start
  href: https://artifacts.apis.io/open-insurance/sandbox/open-insurance-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/open-insurance-sandbox.yml
- group: design
  href: https://artifacts.apis.io/open-insurance/components/open-insurance-components.yml
  title: ''
  type: Components
  url: components/open-insurance-components.yml
- group: design
  href: https://artifacts.apis.io/open-insurance/data-model/open-insurance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-insurance-data-model.yml
- group: build
  href: https://artifacts.apis.io/open-insurance/packages/open-insurance-packages.yml
  title: ''
  type: Packages
  url: packages/open-insurance-packages.yml
- group: build
  href: https://artifacts.apis.io/open-insurance/packages/open-insurance-packages.yml
  title: ''
  type: SDKs
  url: packages/open-insurance-packages.yml
- group: agent
  href: https://artifacts.apis.io/open-insurance/well-known/open-insurance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/open-insurance-well-known.yml
- group: agent
  href: https://artifacts.apis.io/open-insurance/mcp/open-insurance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/open-insurance-mcp.yml
- group: build
  href: https://artifacts.apis.io/open-insurance/mcp/open-insurance-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/open-insurance-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/open-insurance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/open-insurance/llms/open-insurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/open-insurance-llms.txt
- group: commercial
  href: https://artifacts.apis.io/open-insurance/terms/open-insurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/open-insurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/open-insurance/eligibility/open-insurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/open-insurance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/open-insurance/ai-preferences/open-insurance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/open-insurance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/open-insurance/data-license/open-insurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/open-insurance-data-license.yml
created: '2026-07-25'
description: Open Insurance Pty Limited (ABN 23 166 949 444, AFSL 451712), trading as Open, is an Australian insurtech and underwriting agency that packages car, home and contents, landlord and travel cover as an embedded product other brands can sell. Open is not a carrier — it holds a binding authority from the insurer, acts as the insurer's agent to issue, vary, renew and cancel policies and to handle claims, and appoints partner brands as authorised representatives. Huddle Insurance is a business name of Open, and partner programs include Bupa and the SuperSaveClub marketplace; the business also operates in the United Kingdom and New Zealand from its Australian home market. Its API posture is real but narrow and partner-gated. Open runs a public, unauthenticated ReadMe developer hub at developers.beopen.com covering the Open.js browser SDK, the Open.Widget embed and a URL-handover redirect, plus exactly one documented server-side REST operation — POST /v1/policy/coc, Retrieve a Certificate
  of Currency — for which a real OpenAPI 3.0.3 definition is published. Quote is only prepared and polled through the SDK; bind, issue, policy servicing and claims all happen inside Open's hosted (optionally white-labelled) journey rather than over an API, and there is no public FNOL, webhook, GraphQL or Postman surface. API keys and secrets are issued by Open at partner account creation — there is no self-serve signup — and no ACORD, AL3 or NGDS reference appears anywhere on the site or in the documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Open
nav: Providers
network: true
overview: 'Open publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Policy API, and 1 more. Tagged areas include Insurance, Australia, Insurtech, Embedded Insurance, and Property and Casualty.


  The Open catalog on APIs.io includes 1 Spectral governance ruleset.


  Open''s developer surface includes documentation, API reference, authentication, status page, developer portal, getting-started guide, support, and 36 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Open API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: open-insurance-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 16.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.58
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 44.7
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/open-insurance/open-insurance-2026-08-07T190517.png
security:
- kind: authentication
  name: Open Authentication
  slug: open-insurance-authentication
  summary_line: apiKey/jwt-bearer (deprecated) · 5 schemes
- kind: domain-security
  name: Open Domain Security
  slug: open-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Embed an Open insurance quote and hand the customer over
  slug: open-insurance-embedded-quote-handover
  url: https://artifacts.apis.io/open-insurance/skills/open-insurance-embedded-quote-handover.md
- name: Retrieve a Certificate of Currency from Open
  slug: open-insurance-retrieve-certificate-of-currency
  url: https://artifacts.apis.io/open-insurance/skills/open-insurance-retrieve-certificate-of-currency.md
slug: open-insurance
tags:
- Insurance
- Australia
- Insurtech
- Embedded Insurance
- Property and Casualty
- Travel Insurance
- Underwriting
- Policy Administration
- White Label
- Quotes
website: https://www.beopen.com/
---
