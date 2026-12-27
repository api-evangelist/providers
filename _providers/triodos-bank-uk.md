---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 1
  name: Triodos Bank UK Agentic Access
  operation_count: 101
  slug: triodos-bank-uk-agentic-access
  summary_line: 101 operations · 49 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api-ma.triodos.com/xs2a-bg
  baseurl_source: declared
  description: 'This service may be used by an AISP to request information about the account of a PSU. The account is managed by the ASPSP providing the XS2A Interface. Functionality and restrictions of this service '
  name: Triodos Bank UK Account Information Service API
  slug: triodos-bank-uk-account-information-service-api
- baseURL: https://api-ma.triodos.com/xs2a-bg
  baseurl_source: declared
  description: The Authorization Endpoint performs authentication of the end-user.
  name: Triodos Bank UK Authorization Endpoint API
  slug: triodos-bank-uk-authorization-endpoint-api
- baseURL: https://api-ma.triodos.com/xs2a-bg
  baseurl_source: declared
  description: The Client Registration Endpoint performs registration of the client.
  name: Triodos Bank UK Client Registration Endpoint API
  slug: triodos-bank-uk-client-registration-endpoint-api
- baseURL: https://api-ma.triodos.com/xs2a-bg
  baseurl_source: declared
  description: The Configuration Endpoint provides configuration information about this OpenID service.
  name: Triodos Bank UK Configuration Endpoint API
  slug: triodos-bank-uk-configuration-endpoint-api
- baseURL: https://api-ma.triodos.com/xs2a-bg
  baseurl_source: declared
  description: This service may be used by a PIISP to request a confirmation of the availability of specific funds on the account of a PSU. The account is managed by the ASPSP providing the XS2A Interface. Functiona
  name: Triodos Bank UK Confirmation of Funds Service API
  slug: triodos-bank-uk-confirmation-of-funds-service-api
- baseURL: https://api-ma.triodos.com/xs2a-bg
  baseurl_source: declared
  description: The Extended Account Information Service API from Triodos Bank UK — 4 operation(s) for extended account information service.
  name: Triodos Bank UK Extended Account Information Service API
  slug: triodos-bank-uk-extended-account-information-service-api
- baseURL: https://api-ma.triodos.com/xs2a-bg
  baseurl_source: declared
  description: The Initial Access Token Service API from Triodos Bank UK — 1 operation(s) for initial access token service.
  name: Triodos Bank UK Initial Access Token Service API
  slug: triodos-bank-uk-initial-access-token-service-api
- baseURL: https://api-ma.triodos.com/xs2a-bg
  baseurl_source: declared
  description: This service may be used by a PISP to initiate a single payment on behalf of a PSU using a given account of that PSU. The account is managed by the ASPSP providing the XS2A Interface. Functionality an
  name: Triodos Bank UK Payment Initiation Service API
  slug: triodos-bank-uk-payment-initiation-service-api
- baseURL: https://api-ma.triodos.com/xs2a-bg
  baseurl_source: declared
  description: The Token Endpoint provides and revokes access tokens and refresh tokens.
  name: Triodos Bank UK Token Endpoint API
  slug: triodos-bank-uk-token-endpoint-api
- baseURL: https://api-ma.triodos.com/xs2a-bg
  baseurl_source: declared
  description: The UserInfo Endpoint provides information about the authenticated end-user.
  name: Triodos Bank UK UserInfo Endpoint API
  slug: triodos-bank-uk-userinfo-endpoint-api
artifact_total: 21
collections:
- collection_type: open
  name: Triodos Auth service
  slug: open-triodos-bank-uk-auth
- collection_type: open
  name: Triodos XS2A BG service
  slug: open-triodos-bank-uk-xs2a
common:
- group: other
  href: https://artifacts.apis.io/triodos-bank-uk/capabilities/triodos-bank-uk-capability-edges.yml
  title: Triodos Bank UK Business Capability Map
  type: CapabilityMap
  url: capabilities/triodos-bank-uk-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/triodos-bank-uk/security/triodos-bank-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/triodos-bank-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/triodos-bank-uk/security/triodos-bank-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triodos-bank-uk-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/triodos-bank-uk/agentic-access/triodos-bank-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/triodos-bank-uk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/triodos-bank-uk/security/triodos-bank-uk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/triodos-bank-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/triodos-bank-uk/well-known/triodos-bank-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/triodos-bank-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/triodos-bank-uk/well-known/triodos-bank-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/triodos-bank-uk-well-known.yml
- group: auth
  href: https://artifacts.apis.io/triodos-bank-uk/authentication/triodos-bank-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/triodos-bank-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/triodos-bank-uk/scopes/triodos-bank-uk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/triodos-bank-uk-scopes.yml
- group: design
  href: https://artifacts.apis.io/triodos-bank-uk/conventions/triodos-bank-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/triodos-bank-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/triodos-bank-uk/conventions/triodos-bank-uk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/triodos-bank-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/triodos-bank-uk/errors/triodos-bank-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/triodos-bank-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/triodos-bank-uk/lifecycle/triodos-bank-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/triodos-bank-uk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/triodos-bank-uk/conformance/triodos-bank-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/triodos-bank-uk-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.triodos.co.uk/open-banking-developers
- group: start
  href: https://artifacts.apis.io/triodos-bank-uk/sandbox/triodos-bank-uk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/triodos-bank-uk-sandbox.yml
- group: design
  href: https://artifacts.apis.io/triodos-bank-uk/data-model/triodos-bank-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/triodos-bank-uk-data-model.yml
- group: agent
  href: https://artifacts.apis.io/triodos-bank-uk/mcp/triodos-bank-uk-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/triodos-bank-uk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/triodos-bank-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/triodos-bank-uk/overlays/triodos-bank-uk-xs2a-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/triodos-bank-uk-xs2a-overlay.yaml
- group: other
  href: https://artifacts.apis.io/triodos-bank-uk/overlays/triodos-bank-uk-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/triodos-bank-uk-auth-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/triodos-bank-uk/changelog/triodos-bank-uk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/triodos-bank-uk-changelog.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.triodos.com/reference
- group: start
  title: ''
  type: SignUp
  url: https://developer.triodos.com/docs/registration
- group: company
  title: ''
  type: Website
  url: https://www.triodos.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.triodos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.triodos.com/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.triodos.com/docs/getting-started
- group: other
  title: ''
  type: OpenBanking
  url: https://www.triodos.co.uk/open-banking-developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.triodos.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://developer.triodos.com/docs/support
- group: company
  title: ''
  type: Blog
  url: https://www.triodos.co.uk/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/triodos-bank
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.triodos.co.uk/privacy-statement
- group: agent
  href: https://artifacts.apis.io/triodos-bank-uk/llms/triodos-bank-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/triodos-bank-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/triodos-bank-uk/privacy/triodos-bank-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/triodos-bank-uk-privacy-policy.yml
created: '2026-07-23'
description: Triodos Bank UK Limited is a values-based, sustainability-focused bank headquartered in Bristol, England, and the UK arm of Triodos Bank N.V. (founded 1980, Netherlands), one of Europe's leading ethical banks. Ownership of the parent sits with the SAAT foundation (Stichting Administratiekantoor Aandelen Triodos Bank), which issues depositary receipts rather than tradable shares, so Triodos is neither a conventional listed plc nor a customer mutual; it is a certified B Corporation that lends only to organisations delivering positive social, environmental, and cultural impact. Triodos Bank UK Ltd (company no. 11379025) is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and PRA (FRN 817008). As an FCA-authorised ASPSP it meets UK Open Banking / PSD2 obligations, but - unlike the CMA9 - it is a specialist lender that implements the Berlin Group NextGenPSD2 (XS2A) standard rather than the OBIE UK Read/Write standard, publishing a
  single developer platform at developer.triodos.com covering its UK, Netherlands, and Belgium account holders. Its production XS2A APIs provide Account Information (AIS), Payment Initiation (PIS), and Confirmation of Funds (CoF) services, secured with OAuth2/OpenID Connect authorization, mutual-TLS client authentication, eIDAS/QWAC certificates, and PSD2 strong customer authentication, with a full sandbox for onboarding and testing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Triodos Bank UK
nav: Providers
network: true
overview: 'Triodos Bank UK publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account Information Service API, Authorization Endpoint API, Client Registration Endpoint API, and 7 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and XS2A.


  The Triodos Bank UK catalog on APIs.io includes 1 Spectral governance ruleset.


  Triodos Bank UK''s developer surface includes authentication, sandbox, changelog, API reference, signup flow, documentation, getting-started guide, and 29 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Triodos Bank UK API Rules
  rule_count: 63
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 13
  slug: triodos-bank-uk-rules
scopes:
- name: Triodos Bank UK Scopes
  scope_count: 5
  slug: triodos-bank-uk-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.81
      facet: regulatory
      mean: 20.4
      score: 59.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.53
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 24.5
    contract_governance: 18.2
    contract_quality: 47.8
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: berlin-group-nextgenpsd2
    - jurisdiction: EU
      standard: eidas
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 59.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/triodos-bank-uk/triodos-bank-uk-2026-08-17T082439.png
security:
- kind: authentication
  name: Triodos Bank UK Authentication
  slug: triodos-bank-uk-authentication
  summary_line: oauth2/openIdConnect/mutualTLS/httpMessageSignature/http-basic · 4 schemes
- kind: domain-security
  name: Triodos Bank UK Domain Security
  slug: triodos-bank-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Triodos Bank UK Vulnerability Disclosure
  slug: triodos-bank-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Access Triodos account information (AIS)
  slug: triodos-bank-uk-account-information
  url: https://artifacts.apis.io/triodos-bank-uk/skills/triodos-bank-uk-account-information.md
- name: Confirm availability of funds (CoF / CBPII)
  slug: triodos-bank-uk-confirmation-of-funds
  url: https://artifacts.apis.io/triodos-bank-uk/skills/triodos-bank-uk-confirmation-of-funds.md
- name: Initiate and authorise a Triodos payment (PIS)
  slug: triodos-bank-uk-initiate-payment
  url: https://artifacts.apis.io/triodos-bank-uk/skills/triodos-bank-uk-initiate-payment.md
slug: triodos-bank-uk
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- XS2A
- Berlin Group
- United Kingdom
- Payments
- Account Information
- Confirmation of Funds
- Ethical Banking
- Sustainable Finance
- Specialist Lender
website: https://www.triodos.co.uk/
---
