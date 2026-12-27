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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Code4rena provides a competitive audit platform; no public REST/GraphQL API is documented.
  name: Code4rena API
  slug: code4rena-api-2
- description: Code4rena API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Code4rena API
  slug: code4rena-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/code4rena/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/code4rena/rules/code4rena-rules.yml
  title: ''
  type: Spectral
  url: rules/code4rena-rules.yml
- group: design
  href: https://artifacts.apis.io/code4rena/vocabulary/code4rena-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/code4rena-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/code4rena/conformance/code4rena-conformance.yml
  title: ''
  type: Conformance
  url: conformance/code4rena-conformance.yml
- group: other
  href: https://artifacts.apis.io/code4rena/hosts/code4rena-hosts.yml
  title: ''
  type: Hosts
  url: hosts/code4rena-hosts.yml
- group: other
  href: https://artifacts.apis.io/code4rena/vendors/code4rena-vendors.yml
  title: ''
  type: Vendors
  url: vendors/code4rena-vendors.yml
- group: build
  href: https://artifacts.apis.io/code4rena/packages/code4rena-packages.yml
  title: ''
  type: SDKs
  url: packages/code4rena-packages.yml
- group: build
  href: https://artifacts.apis.io/code4rena/packages/code4rena-packages.yml
  title: ''
  type: Packages
  url: packages/code4rena-packages.yml
- group: start
  title: ''
  type: Login
  url: https://code4rena.com/login
- group: company
  title: ''
  type: Website
  url: https://code4rena.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.code4rena.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.code4rena.com/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/code-423n4
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.code4rena.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.code4rena.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://code4rena.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/code4rena/well-known/code4rena-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/code4rena-security.txt
- group: agent
  href: https://artifacts.apis.io/code4rena/well-known/code4rena-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/code4rena-well-known.yml
- group: agent
  href: https://artifacts.apis.io/code4rena/llms/code4rena-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/code4rena-llms.txt
- group: auth
  href: https://artifacts.apis.io/code4rena/security/code4rena-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/code4rena-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/code4rena/security/code4rena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/code4rena-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/code4rena/terms/code4rena-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/code4rena-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/code4rena/privacy/code4rena-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/code4rena-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/code4rena/eligibility/code4rena-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/code4rena-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/code4rena/ai-preferences/code4rena-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/code4rena-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/code4rena/data-license/code4rena-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/code4rena-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: Documentation is publicly available but provides no machine-readable API specification.
  evidence:
  - status: 200
    url: https://docs.code4rena.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Code4rena (C4) is a competitive smart-contract security auditing platform that connects Web3/DeFi projects (sponsors) with a global community of security researchers (wardens) through time-boxed competitive audits and ongoing bug bounties. Sponsors fund an audit, wardens compete to surface vulnerabilities, and judges rate severity, validity, and quality to distribute awards via a ranked-curve incentive model. Over five years the platform ran 512+ audits, engaged 16,600+ researchers, and surfaced 26,898 findings including 1,607 high-severity vulnerabilities. Code4rena announced it is winding down operations, seeing active competitions and bounties through to completion. This API Evangelist profile was surfaced as a paradigm portfolio company; the platform is web/app-based with GitBook documentation and does not publish a public REST/GraphQL API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/code4rena.png
layout: provider
modified: '2026-07-18'
name: Code4rena
nav: Providers
network: true
overview: 'Code4rena is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Smart Contracts, Web3, and DeFi.


  The Code4rena catalog on APIs.io includes 1 Spectral governance ruleset.


  Code4rena''s developer surface includes documentation, getting-started guide, and 24 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Code4rena API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: code4rena-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 28.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.35
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 34.2
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 30.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/code4rena/code4rena-2026-07-25T205908.png
security:
- kind: domain-security
  name: Code4rena Domain Security
  slug: code4rena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Code4rena Vulnerability Disclosure
  slug: code4rena-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: code4rena
tags:
- Company
- Security
- Smart Contracts
- Web3
- DeFi
- Auditing
- Bug Bounty
- Blockchain
website: https://code4rena.com
---
