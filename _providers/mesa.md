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
    error_semantics: false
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
    pagination_ratio: paginated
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
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.joinmesa.com/v1
  baseurl_source: declared
  description: Exchange API keys for a session token.
  name: Mesa Authentication API
  slug: mesa-authentication-api
- baseURL: https://api.joinmesa.com/v1
  baseurl_source: declared
  description: Retrieve invoices for the authenticated user.
  name: Mesa Invoices API
  slug: mesa-invoices-api
artifact_total: 10
collections:
- collection_type: open
  name: Mesa Partner Authentication API
  slug: open-mesa-authentication-api
- collection_type: open
  name: Mesa Partner Authentication Invoices API
  slug: open-mesa-invoices-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.joinmesa.com/blog/
- group: other
  href: https://artifacts.apis.io/mesa/overlays/mesa-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mesa-partner-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.joinmesa.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partners.joinmesa.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joinmesa.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.joinmesa.com/partner-api/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.joinmesa.com/embedded-ui/quickstart
- group: auth
  href: https://artifacts.apis.io/mesa/authentication/mesa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mesa-authentication.yml
- group: start
  title: ''
  type: SignUp
  url: https://partners.joinmesa.com
- group: operate
  title: ''
  type: Support
  url: mailto:support@joinmesa.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinmesa.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinmesa.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.joinmesa.com
- group: auth
  title: ''
  type: Compliance
  url: https://trust.joinmesa.com
- group: design
  href: https://artifacts.apis.io/mesa/conventions/mesa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mesa-conventions.yml
- group: design
  href: https://artifacts.apis.io/mesa/components/mesa-components.yml
  title: ''
  type: Components
  url: components/mesa-components.yml
- group: design
  href: https://artifacts.apis.io/mesa/data-model/mesa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mesa-data-model.yml
- group: design
  href: https://artifacts.apis.io/mesa/conformance/mesa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mesa-conformance.yml
- group: design
  href: https://artifacts.apis.io/mesa/lifecycle/mesa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mesa-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/mesa/llms/mesa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mesa-llms.txt
- group: agent
  href: https://artifacts.apis.io/mesa/mcp/mesa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mesa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mesa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/mesa/security/mesa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mesa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mesa/security/mesa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mesa-domain-security.yml
- group: other
  href: https://artifacts.apis.io/mesa/compliance/mesa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mesa-compliance.yml
created: '2026-07-17'
description: Mesa is a Boulder, Colorado fintech that provides embedded electronic-invoicing, payments, and invoice-financing (early-payment) infrastructure for B2B supplier networks. Suppliers get paid early via ACH while Mesa automates repayment once the buyer settles. Mesa ships as drop-in embedded UI — a JavaScript SDK (MesaClient) that renders Mesa's onboarding, dashboard, and instant-payout flows in an origin-pinned iframe inside a partner's web app — backed by a Partner REST API for user authentication and invoice retrieval. Auth is via API keys (clientId/clientSecret) exchanged for a short-lived JWT, with optional OIDC (Okta, Azure AD, Google). Backed by Matrix Partners; SOC 2.
image: https://www.joinmesa.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Mesa
nav: Providers
network: true
overview: 'Mesa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Authentication API and Invoices API. Tagged areas include Company, Fintech, Payments, Invoice Financing, and Embedded Finance.


  The Mesa catalog on APIs.io includes 1 Spectral governance ruleset.


  Mesa''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, signup flow, support, and 18 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Mesa API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: mesa-rules
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.49
  coverage:
    artifact_dirs: 20
    catalog_earned: 38.5
    catalog_earned_first_party: 0.0
    catalog_gap: 76.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 31.8
    contract_quality: 16.2
    developer_ergonomics: 20.3
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 17.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mesa/mesa-2026-08-07T172620.png
security:
- kind: authentication
  name: Mesa Authentication
  slug: mesa-authentication
  summary_line: apiKey/http/openIdConnect · 3 schemes
- kind: domain-security
  name: Mesa Domain Security
  slug: mesa-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Mesa Trust Center
  slug: mesa-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Embed Mesa early-pay in a partner web app
  slug: mesa-embed-early-pay
  url: https://artifacts.apis.io/mesa/skills/mesa-embed-early-pay.md
- name: Authenticate a user and list their invoices
  slug: mesa-list-invoices
  url: https://artifacts.apis.io/mesa/skills/mesa-list-invoices.md
slug: mesa
tags:
- Company
- Fintech
- Payments
- Invoice Financing
- Embedded Finance
- Early Payment
- ACH
- Supplier Payments
- B2B
website: https://www.joinmesa.com
---
