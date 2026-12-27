---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/odaseva/plans/odaseva-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/odaseva-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/odaseva/rate-limits/odaseva-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/odaseva-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/odaseva/security/odaseva-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/odaseva-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.odaseva.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.odaseva.com/security-trust
- group: auth
  title: ''
  type: Compliance
  url: https://www.odaseva.com/security-trust
- group: auth
  title: ''
  type: Security
  url: https://www.odaseva.com/responsibility-disclosure/
- group: auth
  href: https://artifacts.apis.io/odaseva/security/odaseva-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/odaseva-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/odaseva/security/odaseva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odaseva-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/odaseva/well-known/odaseva-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/odaseva-security.txt
- group: agent
  href: https://artifacts.apis.io/odaseva/well-known/odaseva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/odaseva-well-known.yml
- group: company
  title: ''
  type: Blog
  url: https://www.odaseva.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.odaseva.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.odaseva.com/assets/pdf/Odaseva-Privacy-Policy.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.odaseva.com/assets/pdf/Odaseva-TermsofUse.pdf
- group: operate
  title: ''
  type: StatusPage
  url: https://trust.odaseva.com/
- group: design
  href: https://artifacts.apis.io/odaseva/lifecycle/odaseva-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/odaseva-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/odaseva/cli/odaseva-cli.yml
  title: ''
  type: CLI
  url: cli/odaseva-cli.yml
- group: build
  href: https://artifacts.apis.io/odaseva/packages/odaseva-packages.yml
  title: ''
  type: Packages
  url: packages/odaseva-packages.yml
- group: design
  href: https://artifacts.apis.io/odaseva/conformance/odaseva-conformance.yml
  title: ''
  type: Conformance
  url: conformance/odaseva-conformance.yml
- group: agent
  href: https://artifacts.apis.io/odaseva/llms/odaseva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/odaseva-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/odaseva
- group: start
  title: ''
  type: Login
  url: https://platform.odaseva.com/CBR
- group: other
  href: https://artifacts.apis.io/odaseva/compliance/odaseva-compliance.yml
  title: ''
  type: Attestations
  url: compliance/odaseva-compliance.yml
coverage:
  checked: '2026-08-17'
  detail: Odaseva ships a real, versioned Platform API — the first-party odaseva-cli binary is a REST client for it and exposes an --apiVersion selector — but every path on its host api.odaseva.com answers a Salesforce My Domain 401 login challenge, and the reference that would describe it lives only in the customer knowledge base behind platform.odaseva.com/CBR; there is no developer subdomain at all (docs., developer., api-docs. and ten other candidates are NXDOMAIN) and the 376-URL sitemap contains no API, developer or documentation URL.
  evidence:
  - status: 401
    url: https://api.odaseva.com/openapi.json
  - status: 401
    url: https://api.odaseva.com/v1/openapi.json
  - status: 404
    url: https://www.odaseva.com/developers
  - status: 404
    url: https://www.odaseva.com/.well-known/agent-card.json
  - status: 404
    url: https://api.odaseva.com/mcp
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: 'Odaseva is an enterprise data security, backup, and governance platform purpose-built for large, complex Salesforce environments. It provides data backup and recovery, archiving, seeding and anonymization/masking, encryption and key management, privacy and data-residency controls, and data governance for regulated enterprises. Odaseva holds SOC 2 Type II, ISO 27001:2022, HITRUST, HIPAA, GDPR, CCPA, TISAX, IRAP, MLPS 2.0, and CSA STAR Level 2, with independent audits by Ernst & Young. Surfaced as a portfolio company of Partech and added to the API Evangelist network. Odaseva runs as a Salesforce-hosted application (api.odaseva.com and platform.odaseva.com are Salesforce My Domain hosts) and does have a versioned Odaseva Platform API, but it is customer-gated: every unauthenticated request returns a Salesforce login challenge and there is no public developer portal, OpenAPI, or reference. The one publicly installable client is the first-party Odaseva CLI on npm, last released
  2022-12-09; no server-side SDK is published on any registry. Odaseva runs an Atlassian Statuspage at trust.odaseva.com.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/odaseva.png
layout: provider
modified: '2026-08-17'
name: Odaseva
nav: Providers
network: true
overview: 'Odaseva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure Saas, Salesforce, Data Protection, and Backup.


  Odaseva''s developer surface includes engineering blog, support, CLI, and 21 more developer resources.'
plans:
- name: Odaseva Plans Pricing
  plan_count: 0
  slug: odaseva-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Odaseva Rate Limits
  slug: odaseva-rate-limits
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 22.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 26.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/odaseva/odaseva-2026-08-07T185947.png
security:
- kind: authentication
  name: Odaseva Authentication
  slug: odaseva-authentication
  summary_line: oauth2/password-login · 2 schemes
- kind: domain-security
  name: Odaseva Domain Security
  slug: odaseva-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Odaseva Vulnerability Disclosure
  slug: odaseva-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Odaseva Trust Center
  slug: odaseva-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, HITRUST, HIPAA, GDPR, CCPA, Privacy Shield, TISAX, IRAP, MLPS 2.0, CSA STAR Level 2
slug: odaseva
tags:
- Company
- Infrastructure Saas
- Salesforce
- Data Protection
- Backup
- Data Governance
- Security
- Compliance
- Privacy
website: https://www.odaseva.com/
---
