---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Silverfort REST API (internally the "Raven" service) exposes user and resource risk read and write, service-account inventory and insights, policy control, and enrollment. Access is controlled by '
  name: Silverfort REST API
  slug: silverfort-rest-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.silverfort.com/feed/
- group: design
  href: https://artifacts.apis.io/silverfort/lifecycle/silverfort-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/silverfort-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.silverfort.com/
- group: design
  href: https://artifacts.apis.io/silverfort/conformance/silverfort-conformance.yml
  title: ''
  type: Conformance
  url: conformance/silverfort-conformance.yml
- group: auth
  href: https://artifacts.apis.io/silverfort/conformance/silverfort-conformance.yml
  title: ''
  type: Compliance
  url: conformance/silverfort-conformance.yml
- group: auth
  href: https://artifacts.apis.io/silverfort/security/silverfort-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/silverfort-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/silverfort/security/silverfort-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silverfort-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.silverfort.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.silverfort.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.silverfort.com/product-documentation/docs/en/silverfort-rest-api-reference50-1
- group: operate
  title: ''
  type: Support
  url: https://support.silverfort.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.silverfort.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/silverfort-open-source
- group: commercial
  title: ''
  type: Pricing
  url: https://www.silverfort.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.silverfort.com/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.silverfort.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.silverfort.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/silverfort/llms/silverfort-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silverfort-llms.txt
- group: commercial
  href: https://artifacts.apis.io/silverfort/terms/silverfort-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/silverfort-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/silverfort/privacy/silverfort-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silverfort-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/silverfort/eligibility/silverfort-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/silverfort-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/silverfort/ai-preferences/silverfort-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/silverfort-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/silverfort/data-license/silverfort-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/silverfort-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: The Silverfort REST API Reference at docs.silverfort.com 302s to a Document360 OIDC login at identity.document360.io, and that docs host then answers HTTP 200 with the identical ~10.7KB login shell for every path — /openapi.json, /swagger.json and /llms.txt included — while the live API host raven.silverfort.io serves "Silverfort Raven is UP :-)" and a real 404 for every spec location.
  evidence:
  - status: 302
    url: https://docs.silverfort.com/product-documentation/docs/en/silverfort-rest-api-reference50-1
  - status: 404
    url: https://raven.silverfort.io/openapi.json
  - status: 200
    url: https://raven.silverfort.io/
  reason: customer-only-docs
  state: gated
created: '2026-08-05'
description: Silverfort is an identity security platform that protects human and non-human identities across hybrid environments — on-premises, cloud, and legacy — without agents, proxies, or changes to existing infrastructure. Its Runtime Access Protection (RAP) technology integrates inline with existing IAM infrastructure (Active Directory, Entra ID, Okta, Ping, AWS) and evaluates every authentication attempt in real time before access is granted, extending MFA, identity threat detection and response (ITDR), identity security posture management (ISPM), privileged access security, service-account and non-human-identity governance, and AI agent security to resources that traditional identity tooling cannot reach. Founded in 2016 and headquartered in Dallas, Texas, Silverfort exposes a REST API (the "Raven" service at raven.silverfort.io, with EU and Singapore regional hosts) covering user and resource risk, service-account inventory and insights, policies and enrollment — but the REST API
  reference is published only inside a customer-authenticated knowledge base, so no public machine-readable contract is available.
image: https://www.silverfort.com/wp-content/uploads/2025/02/cropped-Silverfort-Symbol-Pos-RGB.png?w=192
layout: provider
modified: '2026-10-06'
name: Silverfort
nav: Providers
network: true
overview: 'Silverfort is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity, Security, Authentication, and Multi-Factor Authentication.


  Silverfort''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, and 17 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 25.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.76
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silverfort/silverfort-2026-09-02T155514.png
security:
- kind: domain-security
  name: Silverfort Domain Security
  slug: silverfort-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Silverfort Trust Center
  slug: silverfort-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: silverfort
tags:
- Company
- Identity
- Security
- Authentication
- Multi-Factor Authentication
- Identity Security
- Active Directory
- Zero Trust
- Non-Human Identity
- Cybersecurity
- ITDR
- Service Accounts
website: https://www.silverfort.com/
---
