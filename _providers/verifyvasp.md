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
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: VerifyVASP Agentic Access
  operation_count: 27
  slug: verifyvasp-agentic-access
  summary_line: 27 operations · 19 acting
api_count: 2
apis:
- baseURL: https://<enclave-endpoint>
  baseurl_source: declared
  description: The Enclave API API from VerifyVASP, for enclave api.
  name: VerifyVASP Enclave API
  slug: verifyvasp-enclave-api-api
- baseURL: https://<enclave-endpoint>
  baseurl_source: declared
  description: The VASP API API from VerifyVASP, for vasp api.
  name: VerifyVASP VASP API
  slug: verifyvasp-vasp-api-api
- baseURL: https://<enclave-endpoint>
  baseurl_source: declared
  description: The VN Enclave API API from VerifyVASP, for vn enclave api.
  name: VerifyVASP VN Enclave API
  slug: verifyvasp-vn-enclave-api-api
- baseURL: https://<enclave-endpoint>
  baseurl_source: declared
  description: The VN VASP API API from VerifyVASP, for vn vasp api.
  name: VerifyVASP VN VASP API
  slug: verifyvasp-vn-vasp-api-api
artifact_total: 13
asyncapis:
- description: ''
  name: Verifyvasp Webhooks
  slug: verifyvasp-webhooks
common:
- group: build
  href: https://artifacts.apis.io/verifyvasp/integrations/verifyvasp-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/verifyvasp-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/verifyvasp/agentic-access/verifyvasp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verifyvasp-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/verifyvasp/rules/verifyvasp-rules.yml
  title: ''
  type: Spectral
  url: rules/verifyvasp-rules.yml
- group: design
  href: https://artifacts.apis.io/verifyvasp/vocabulary/verifyvasp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verifyvasp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/verifyvasp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/verifyvasp/asyncapi/verifyvasp-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/verifyvasp-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/verifyvasp/changelog/verifyvasp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/verifyvasp-changelog.yml
- group: design
  href: https://artifacts.apis.io/verifyvasp/conventions/verifyvasp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/verifyvasp-conventions.yml
- group: start
  href: https://artifacts.apis.io/verifyvasp/sandbox/verifyvasp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/verifyvasp-sandbox.yml
- group: design
  href: https://artifacts.apis.io/verifyvasp/lifecycle/verifyvasp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/verifyvasp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/verifyvasp/errors/verifyvasp-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/verifyvasp-error-codes.yml
- group: design
  href: https://artifacts.apis.io/verifyvasp/errors/verifyvasp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verifyvasp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verifyvasp/conformance/verifyvasp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verifyvasp-conformance.yml
- group: other
  href: https://artifacts.apis.io/verifyvasp/overlays/verifyvasp-tr-integration-steps-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/verifyvasp-tr-integration-steps-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/verifyvasp/llms/verifyvasp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verifyvasp-llms.txt
- group: other
  href: https://artifacts.apis.io/verifyvasp/hosts/verifyvasp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/verifyvasp-hosts.yml
- group: other
  href: https://artifacts.apis.io/verifyvasp/vendors/verifyvasp-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/verifyvasp-vendors.yml
- group: build
  href: https://artifacts.apis.io/verifyvasp/packages/verifyvasp-packages.yml
  title: ''
  type: SDKs
  url: packages/verifyvasp-packages.yml
- group: build
  href: https://artifacts.apis.io/verifyvasp/packages/verifyvasp-packages.yml
  title: ''
  type: Packages
  url: packages/verifyvasp-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.verifyvasp.com/reference
- group: auth
  href: https://artifacts.apis.io/verifyvasp/authentication/verifyvasp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verifyvasp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/verifyvasp/security/verifyvasp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verifyvasp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.verifyvasp.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verifyvasp.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.verifyvasp.com/reference/onboarding
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.verifyvasp.com/reference/change-logs
- group: company
  title: ''
  type: Blog
  url: https://www.verifyvasp.com/en/news/
- group: operate
  title: ''
  type: Support
  url: https://www.verifyvasp.com/en/company/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.verifyvasp.com/en/company/faq/
- group: company
  title: ''
  type: About
  url: https://www.verifyvasp.com/en/company/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verifyvasp.com/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.verifyvasp.com/en/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://sg.linkedin.com/company/verifyvasp
created: '2026-12-24'
description: VerifyVASP is a Singapore-headquartered RegTech company providing a FATF Recommendation 16 compliant Travel Rule solution for virtual asset service providers (VASPs). Its products include the Travel Rule Protocol (peer-to-peer encrypted messaging for exchanging originator and beneficiary data between VASPs), the VerifyName Protocol (real-time identity matching for first-party transfers in non-obliged jurisdictions), and VerifyWallet (cryptographic ownership proof for self-hosted wallets). Members integrate through a self-hosted enclave and documented REST APIs and callbacks, using the IVMS101 data standard.
image: https://www.verifyvasp.com/images/verifyvasp-og.webp
layout: provider
modified: '2026-12-24'
name: VerifyVASP
nav: Providers
network: true
overview: 'VerifyVASP publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Enclave API, VASP API, VN Enclave API, and 1 more. Tagged areas include Company, Travel Rule, Compliance, RegTech, and Virtual Assets.


  The VerifyVASP catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  VerifyVASP''s developer surface includes changelog, sandbox, API reference, authentication, documentation, getting-started guide, engineering blog, and 26 more developer resources.'
plans:
- name: VerifyVASP Plans Pricing
  plan_count: 0
  slug: verifyvasp-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: VerifyVASP Rate Limits
  slug: verifyvasp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: VerifyVASP API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: verifyvasp-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.05
  coverage:
    artifact_dirs: 26
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 54.7
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VerifyVASP Authentication
  slug: verifyvasp-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: VerifyVASP Domain Security
  slug: verifyvasp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: travel-rule-verification
  slug: verifyvasp-travel-rule-verification
  url: https://artifacts.apis.io/verifyvasp/skills/verifyvasp-travel-rule-verification.md
- name: verifyname-owner-verification
  slug: verifyvasp-verifyname-owner-verification
  url: https://artifacts.apis.io/verifyvasp/skills/verifyvasp-verifyname-owner-verification.md
slug: verifyvasp
tags:
- Company
- Travel Rule
- Compliance
- RegTech
- Virtual Assets
- Cryptocurrency
- KYC
- AML
- Identity Verification
website: https://www.verifyvasp.com/en/
---
