---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://keepersecurity.com
  baseurl_source: spec
  description: The Bi Api API from Keeper Security — 1 operation(s) for bi api.
  name: Keeper Security Bi API
  phrasing_intents:
  - id: get_bi_api_v1_services_partner_create_license
    intent: Provision a family plan license
    question: How do I provision a family plan license for a user?
  phrasing_ops: 1
  slug: keeper-security-bi-api-api
- baseURL: https://keepersecurity.com
  baseurl_source: spec
  description: The Health API from Keeper Security — 1 operation(s) for health.
  name: Keeper Security Health API
  phrasing_intents:
  - id: get_health
    intent: Check the service health
    question: Is the Keeper Security service up and responding?
  phrasing_ops: 1
  slug: keeper-security-health-api
artifact_total: 10
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.keepersecurity.com/pricing/keeperpam/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.keepersecurity.com/legal/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/keeper-security/plans/keeper-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keeper-security-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keeper-security/rules/keeper-security-rules.yml
  title: ''
  type: Spectral
  url: rules/keeper-security-rules.yml
- group: design
  href: https://artifacts.apis.io/keeper-security/json-ld/keeper-security-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keeper-security-context.jsonld
- group: design
  href: https://artifacts.apis.io/keeper-security/vocabulary/keeper-security-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keeper-security-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/keeper-security/data-model/keeper-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keeper-security-data-model.yml
- group: other
  href: https://artifacts.apis.io/keeper-security/hosts/keeper-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keeper-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/keeper-security/vendors/keeper-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keeper-security-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.keepersecurity.com/console/
- group: company
  title: ''
  type: Newsroom
  url: https://www.keepersecurity.com/company/press/?t=news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.keepersecurity.com/getting-started/
- group: company
  title: ''
  type: Website
  url: https://www.keepersecurity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.keeper.io/home/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.keeper.io/home/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Keeper-Security
- group: company
  title: ''
  type: Blog
  url: https://www.keepersecurity.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.keepersecurity.com/support/
- group: start
  title: ''
  type: Login
  url: https://keepersecurity.com/vault/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keepersecurity.com/privacypolicy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://statuspage.keeper.io/
- group: auth
  title: ''
  type: Security
  url: https://keepersecurity.com/security.html
- group: auth
  title: ''
  type: Compliance
  url: https://trust.keeper.io/
- group: build
  href: https://artifacts.apis.io/keeper-security/packages/keeper-security-packages.yml
  title: ''
  type: Packages
  url: packages/keeper-security-packages.yml
- group: build
  href: https://artifacts.apis.io/keeper-security/packages/keeper-security-packages.yml
  title: ''
  type: SDKs
  url: packages/keeper-security-packages.yml
- group: build
  href: https://artifacts.apis.io/keeper-security/cli/keeper-security-cli.yml
  title: ''
  type: CLI
  url: cli/keeper-security-cli.yml
- group: agent
  href: https://artifacts.apis.io/keeper-security/well-known/keeper-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keeper-security-well-known.yml
- group: auth
  href: https://artifacts.apis.io/keeper-security/well-known/keeper-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keeper-security-security.txt
- group: auth
  href: https://artifacts.apis.io/keeper-security/security/keeper-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keeper-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keeper-security/security/keeper-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keeper-security-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keeper-security/security/keeper-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/keeper-security-trust-center.yml
- group: design
  href: https://artifacts.apis.io/keeper-security/conformance/keeper-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keeper-security-conformance.yml
- group: design
  href: https://artifacts.apis.io/keeper-security/lifecycle/keeper-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/keeper-security-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/keeper-security/llms/keeper-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keeper-security-llms.txt
- group: commercial
  href: https://artifacts.apis.io/keeper-security/terms/keeper-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/keeper-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/keeper-security/privacy/keeper-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keeper-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/keeper-security/compliance/keeper-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/keeper-security-compliance.yml
- group: other
  href: https://artifacts.apis.io/keeper-security/eligibility/keeper-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/keeper-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/keeper-security/ai-preferences/keeper-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/keeper-security-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/keeper-security/data-license/keeper-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/keeper-security-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/keeper-security/keeper-agent-kit
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.keepersecurity.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Keeper Security is a zero-knowledge cybersecurity company providing an enterprise password manager, privileged access management (KeeperPAM), secrets management, and dark-web monitoring. For developers, Keeper exposes Keeper Secrets Manager (KSM) — a cloud-based, zero-knowledge platform for securing infrastructure secrets such as API keys, database passwords, and certificates — through a multi-language SDK family (Python, JavaScript/Node, Java/Kotlin, .NET, Go) and the Keeper Commander and KSM command-line interfaces. Keeper does not publish a public REST OpenAPI; integration happens via these SDKs/CLIs, a Commander Service Mode REST API, Terraform providers, and CI/CD plugins. Keeper is FedRAMP High and SOC 2 Type 2 certified with ISO 27001/27017/27018, FIPS 140-3, PCI DSS Level 1, HIPAA, and GDPR compliance.
finops:
- has_sources: true
  method: derived
  name: Keeper Security Finops
  primary_unit: ''
  service_category: ''
  slug: keeper-security-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keeper-security.png
json_schemas:
- name: GetBiApiV1ServicesPartnerCreateLicenseResponse
  property_count: 3
  slug: keeper-security-get-bi-api-v1-services-partner-create-license-response
jsonld:
- class_count: 1
  name: Keeper Security Context
  property_count: 3
  slug: keeper-security-context
layout: provider
modified: '2026-07-19'
name: Keeper Security
nav: Providers
network: true
overview: 'Keeper Security is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Bi API and Health API. Tagged areas include Company, Cybersecurity, Secrets Management, Password Manager, and Privileged Access Management.


  The Keeper Security catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Keeper Security''s developer surface includes pricing, sandbox, getting-started guide, documentation, engineering blog, support, CLI, and 34 more developer resources.'
plans:
- name: Keeper Security Plans Pricing
  plan_count: 4
  slug: keeper-security-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Keeper Security API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: keeper-security-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 50.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.75
  coverage:
    artifact_dirs: 36
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 20.9
    developer_ergonomics: 66.7
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 52.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/keeper-security/keeper-security-2026-07-25T223552.png
security:
- kind: domain-security
  name: Keeper Security Domain Security
  slug: keeper-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Keeper Security Vulnerability Disclosure
  slug: keeper-security-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Keeper Security Trust Center
  slug: keeper-security-trust-center
  summary_line: SOC 2 Type 2, SOC 3, ISO 27001, ISO 27017, ISO 27018, FedRAMP High, GovRAMP High, TX-RAMP, FIPS 140-3, PCI DSS Level 1, HIPAA, GDPR, CCPA, CMMC Level 1, 21 CFR Part 11, ITAR, TrustArc, FSQS-NL
slug: keeper-security
tags:
- Company
- Cybersecurity
- Secrets Management
- Password Manager
- Privileged Access Management
- Zero Knowledge
- Security
- SDK
website: https://www.keepersecurity.com/
---
