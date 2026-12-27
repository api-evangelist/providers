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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.yubico.com/wsapi/2.0
  baseurl_source: declared
  description: Yubico OTP validation operations.
  name: Yubico Validation API
  phrasing_intents:
  - id: verifyOtp
    intent: Verify a YubiKey one-time password
    question: How do I check whether a YubiKey OTP is valid?
  phrasing_ops: 1
  slug: yubico-validation-api
artifact_total: 8
collections:
- collection_type: open
  name: Yubico YubiCloud OTP Validation API
  slug: open-yubico-validation-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/yubico/overview
- group: company
  title: ''
  type: BlogRSS
  url: https://www.yubico.com/feed/
- group: other
  href: https://artifacts.apis.io/yubico/capabilities/yubico-capability-edges.yml
  title: Yubico Business Capability Map
  type: CapabilityMap
  url: capabilities/yubico-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/yubico/overlays/yubico-yubicloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/yubico-yubicloud-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://yubico.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.yubico.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.yubico.com/OTP/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.yubico.com/Software_Projects/YubiCloud_REST_API.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.yubico.com/OTP/OTP_Walk-Through.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Yubico
- group: operate
  title: ''
  type: Support
  url: https://support.yubico.com/
- group: company
  title: ''
  type: Blog
  url: https://www.yubico.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://upgrade.yubico.com/getapikey/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yubico.com/store/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yubico.com/support/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yubico.com/support/terms-conditions/privacy-notice/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.yubico.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://support.yubico.com/hc/en-us/articles/360016614820
- group: build
  href: https://artifacts.apis.io/yubico/packages/yubico-packages.yml
  title: ''
  type: Packages
  url: packages/yubico-packages.yml
- group: build
  href: https://artifacts.apis.io/yubico/packages/yubico-packages.yml
  title: ''
  type: SDKs
  url: packages/yubico-packages.yml
- group: build
  href: https://artifacts.apis.io/yubico/cli/yubico-cli.yml
  title: ''
  type: CLI
  url: cli/yubico-cli.yml
- group: agent
  href: https://artifacts.apis.io/yubico/mcp/yubico-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/yubico-mcp.yml
- group: agent
  href: https://artifacts.apis.io/yubico/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/yubico/llms/yubico-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yubico-llms.txt
- group: agent
  href: https://artifacts.apis.io/yubico/well-known/yubico-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yubico-well-known.yml
- group: auth
  href: https://artifacts.apis.io/yubico/well-known/yubico-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yubico-security.txt
- group: auth
  href: https://artifacts.apis.io/yubico/authentication/yubico-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yubico-authentication.yml
- group: design
  href: https://artifacts.apis.io/yubico/conventions/yubico-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yubico-conventions.yml
- group: design
  href: https://artifacts.apis.io/yubico/errors/yubico-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/yubico-error-codes.yml
- group: design
  href: https://artifacts.apis.io/yubico/lifecycle/yubico-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yubico-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yubico/conformance/yubico-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yubico-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.yubico.com/solutions/cybersecurity-compliance/
- group: auth
  href: https://artifacts.apis.io/yubico/security/yubico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yubico-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yubico/security/yubico-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yubico-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.yubico.com/support/issue-rating-system/
- group: auth
  href: https://artifacts.apis.io/yubico/security/yubico-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/yubico-trust-center.yml
- group: other
  href: https://artifacts.apis.io/yubico/privacy/yubico-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yubico-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yubico/compliance/yubico-compliance.yml
  title: ''
  type: Attestations
  url: compliance/yubico-compliance.yml
- group: other
  href: https://artifacts.apis.io/yubico/eligibility/yubico-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yubico-eligibility.yml
created: '2026-07-17'
description: Yubico is the security company behind the YubiKey hardware authentication device and the inventor of the Yubico One-Time Password (OTP). Its public developer surface centers on YubiCloud, a hosted REST service that verifies Yubico OTPs via a signed HTTPS request to api.yubico.com, alongside a broad set of first-party SDKs and libraries for WebAuthn/FIDO2, PIV smart cards, OATH, OTP, and the YubiHSM 2 across Python, .NET, Java, Android, iOS, and C, plus the ykman command-line tool. Yubico co-authored the FIDO U2F standard, ships FIPS 140-3 validated keys, and holds a SOC 2 Type 2 attestation for its enterprise services.
image: https://www.yubico.com/wp-content/uploads/2021/02/Yubico-Logo.png
layout: provider
modified: '2026-10-06'
name: Yubico
nav: Providers
network: true
overview: 'Yubico publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Validation API. Tagged areas include Company, Enterprise, Authentication, Security, and Identity.


  The Yubico catalog on APIs.io includes 1 Spectral governance ruleset.


  Yubico''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 32 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Yubico API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: yubico-rules
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 56.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.1
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 75.0
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 60.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/yubico/yubico-2026-08-17T083021.png
security:
- kind: authentication
  name: Yubico Authentication
  slug: yubico-authentication
  summary_line: apiKey/hmac-signature · 2 schemes
- kind: domain-security
  name: Yubico Domain Security
  slug: yubico-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Yubico Vulnerability Disclosure
  slug: yubico-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Yubico Trust Center
  slug: yubico-trust-center
  summary_line: SOC 2 Type 2, FIPS 140-3, FIDO2, FIDO U2F, NIST SP 800-63-3 AAL3
skill_count: 1
skills:
- name: Verify a Yubico OTP with YubiCloud
  slug: yubico-verify-otp
  url: https://artifacts.apis.io/yubico/skills/yubico-verify-otp.md
slug: yubico
tags:
- Company
- Enterprise
- Authentication
- Security
- Identity
- Hardware Security
- FIDO2
- WebAuthn
- One-Time Password
website: https://yubico.com
---
