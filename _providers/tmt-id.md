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
    consent_identity: signal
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
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: TMT ID Agentic Access
  operation_count: 17
  slug: tmt-id-agentic-access
  summary_line: 17 operations · 11 acting
api_count: 7
apis:
- baseURL: https://api.tmtverify.com
  baseurl_source: declared
  description: Authenticate user with MNO or OTP. These endpoints can be directly called by the users.
  name: TMT ID Authenticate API
  slug: tmt-id-authenticate-api
- baseURL: https://api.tmtvelocity.com/live
  baseurl_source: contract
  description: The HTTP API API from TMT ID — 3 operation(s) for http api.
  name: TMT ID HTTP API
  slug: tmt-id-http-api-api
- baseURL: https://api.tmtid.com
  baseurl_source: contract
  description: The HTTP API v1.3 API from TMT ID — 2 operation(s) for http api v1.3.
  name: TMT ID HTTP API v1.3 API
  slug: tmt-id-http-api-v1-3-api
- baseURL: https://api.tmtid.com
  baseurl_source: contract
  description: The HTTP API v2.0 API from TMT ID — 3 operation(s) for http api v2.0.
  name: TMT ID HTTP API v2.0 API
  slug: tmt-id-http-api-v2-0-api
- baseURL: https://ea.api.phronesis.tech
  baseurl_source: contract
  description: The Network Biometrics API from TMT ID — 1 operation(s) for network biometrics.
  name: TMT ID Network Biometrics API
  slug: tmt-id-network-biometrics-api
- baseURL: https://api.tmtverify.com
  baseurl_source: declared
  description: Service endpoints
  name: TMT ID Service API
  slug: tmt-id-service-api
- baseURL: https://api.tmtverify.com
  baseurl_source: declared
  description: The Standard API Call API from TMT ID — 1 operation(s) for standard api call.
  name: TMT ID Standard API Call API
  slug: tmt-id-standard-api-call-api
- baseURL: https://ea.api.phronesis.tech
  baseurl_source: contract
  description: The v2 (deprecated) API from TMT ID — 2 operation(s) for v2 (deprecated).
  name: TMT ID v2 (deprecated) API
  slug: tmt-id-v2-deprecated-api
artifact_total: 25
collections:
- collection_type: open
  name: TMT Authenticate API specs
  slug: open-tmt-id-authenticate
- collection_type: open
  name: TMT Live API specs
  slug: open-tmt-id-live
- collection_type: open
  name: Network Biometrics™ by TMT ID
  slug: open-tmt-id-network-biometrics
- collection_type: open
  name: TMT Score API specs
  slug: open-tmt-id-score
- collection_type: open
  name: TMT Teleshield API specs
  slug: open-tmt-id-teleshield
- collection_type: open
  name: TMT Velocity API specs
  slug: open-tmt-id-velocity
- collection_type: open
  name: TMT Verify API specs
  slug: open-tmt-id-verify
common:
- group: other
  href: https://artifacts.apis.io/tmt-id/capabilities/tmt-id-capability-edges.yml
  title: TMT ID Business Capability Map
  type: CapabilityMap
  url: capabilities/tmt-id-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tmt-id/overlays/tmt-id-verify-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tmt-id-verify-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tmt-id/overlays/tmt-id-velocity-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tmt-id-velocity-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tmt-id/overlays/tmt-id-live-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tmt-id-live-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tmt-id/overlays/tmt-id-teleshield-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tmt-id-teleshield-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tmt-id/overlays/tmt-id-score-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tmt-id-score-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tmt-id/overlays/tmt-id-authenticate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tmt-id-authenticate-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tmt-id/overlays/tmt-id-network-biometrics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tmt-id-network-biometrics-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tmtid.com/developers/
- group: agent
  href: https://artifacts.apis.io/tmt-id/well-known/tmt-id-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tmt-id-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tmt-id/well-known/tmt-id-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tmt-id-security.txt
- group: auth
  title: ''
  type: Security
  url: https://tmtid.com/responsible-vulnerability-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/tmt-id/security/tmt-id-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tmt-id-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/tmt-id/llms/tmt-id-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tmt-id-llms.txt
- group: design
  href: https://artifacts.apis.io/tmt-id/conventions/tmt-id-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tmt-id-conventions.yml
- group: design
  href: https://artifacts.apis.io/tmt-id/errors/tmt-id-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tmt-id-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tmt-id/errors/tmt-id-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/tmt-id-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tmt-id/lifecycle/tmt-id-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tmt-id-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tmt-id/conformance/tmt-id-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tmt-id-conformance.yml
- group: start
  href: https://artifacts.apis.io/tmt-id/sandbox/tmt-id-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tmt-id-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tmt-id/data-model/tmt-id-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tmt-id-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tmt-id/mcp/tmt-id-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tmt-id-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tmt-id/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/tmt-id/packages/tmt-id-packages.yml
  title: ''
  type: Packages
  url: packages/tmt-id-packages.yml
- group: agent
  href: https://artifacts.apis.io/tmt-id/agentic-access/tmt-id-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tmt-id-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tmt-id/security/tmt-id-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tmt-id-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tmt-id/security/tmt-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tmt-id-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tmt-id/authentication/tmt-id-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tmt-id-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tmtid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tmtid.com/developers/
- group: start
  title: ''
  type: Portal
  url: https://viteza.tmtanalysis.com/register
- group: start
  title: ''
  type: SignUp
  url: https://viteza.tmtanalysis.com/register
- group: other
  title: ''
  type: Products
  url: https://tmtid.com/products/
- group: company
  title: ''
  type: Blog
  url: https://tmtid.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tmtid.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tmtid.com/privacy-policy/
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://tmtid.com/acceptable-use-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://tmtid.com/trust-centre/
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://tmtid.com/responsible-vulnerability-disclosure-policy/
- group: operate
  title: ''
  type: Support
  url: https://tmtid.com/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://tmtid.com/faq/
- group: other
  title: ''
  type: Glossary
  url: https://tmtid.com/glossary/
- group: other
  title: ''
  type: CaseStudies
  url: https://tmtid.com/case-studies/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tmtid/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tmtid_limited
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCFSippD9W0TL_rNfk8ETCmQ
- group: commercial
  href: https://artifacts.apis.io/tmt-id/terms/tmt-id-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tmt-id-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tmt-id/privacy/tmt-id-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tmt-id-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tmt-id/eligibility/tmt-id-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tmt-id-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tmt-id/data-license/tmt-id-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tmt-id-data-license.yml
created: '2026-07-25'
description: 'TMT ID (trading name of TMT Analysis Limited, London) is a United Kingdom mobile number intelligence and anti-fraud data provider that sits between the mobile network operators and the businesses that need to trust a phone number. Founded in 2017 as TMT Analysis, it acquired Phronesis Technologies in 2023 and rebranded to TMT ID in 2024. It does not own network infrastructure; it aggregates operator, numbering-plan and ENUM data and resells it as real-time REST lookups — number validity and reachability, current network and portability, SIM-swap and device-change events, subscriber-data matching, risk scoring, telephony-fraud and routing intelligence, and silent network authentication as an alternative to SMS OTP. Its API posture is genuinely open by telecom standards: seven product APIs are documented publicly as ReDoc-rendered OpenAPI 3.0 documents at tmtid.com/developer with no login, and the Viteza portal offers self-serve signup with 500 free queries. Credentials for the
  production APIs are still issued through a commercial onboarding conversation rather than instant key generation. TMT ID states on its own site that it is a GSMA Open Gateway member, but it publishes no CAMARA-conformant API — its SIM-swap and network-authentication products ship under TMT ID''s own proprietary schemas, which is the honest position of most of the identity-and-antifraud layer of this market.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: TMT ID
nav: Providers
network: true
overview: 'TMT ID publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authenticate API, HTTP API, HTTP API v1.3 API, and 5 more. Tagged areas include Telecommunications, United Kingdom, Identity Verification, Mobile Identity, and SIM Swap.


  The TMT ID catalog on APIs.io includes 1 Spectral governance ruleset.


  TMT ID''s developer surface includes sandbox, authentication, documentation, developer portal, signup flow, engineering blog, support, and 43 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: TMT ID API Rules
  rule_count: 51
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 8
  slug: tmt-id-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.64
  coverage:
    artifact_dirs: 32
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 49.9
    developer_ergonomics: 52.9
    discoverability: 78.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tmt-id/tmt-id-2026-08-17T082402.png
security:
- kind: authentication
  name: TMT ID Authentication
  slug: tmt-id-authentication
  summary_line: apiKey/http · 8 schemes
- kind: domain-security
  name: TMT ID Domain Security
  slug: tmt-id-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TMT ID Vulnerability Disclosure
  slug: tmt-id-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: TMT ID Trust Center
  slug: tmt-id-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Route and screen traffic with Live, Velocity and TeleShield
  slug: tmt-id-routing-and-fraud-intelligence
  url: https://artifacts.apis.io/tmt-id/skills/tmt-id-routing-and-fraud-intelligence.md
- name: Authenticate a user with silent network authentication
  slug: tmt-id-silent-network-authentication
  url: https://artifacts.apis.io/tmt-id/skills/tmt-id-silent-network-authentication.md
- name: Check for SIM swap and device change with Network Biometrics
  slug: tmt-id-sim-swap-check
  url: https://artifacts.apis.io/tmt-id/skills/tmt-id-sim-swap-check.md
- name: Verify a mobile number with TMT Verify
  slug: tmt-id-verify-number
  url: https://artifacts.apis.io/tmt-id/skills/tmt-id-verify-number.md
slug: tmt-id
tags:
- Telecommunications
- United Kingdom
- Identity Verification
- Mobile Identity
- SIM Swap
- Fraud Prevention
- Number Intelligence
- Silent Network Authentication
- GSMA Open Gateway
- Network APIs
- ENUM
- KYC
website: https://tmtid.com/
---
