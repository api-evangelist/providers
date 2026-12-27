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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.kybb.app.merklescience.com/api/v1
  baseurl_source: declared
  description: Query and retrieve off-chain VASP due-diligence entities.
  name: Merkle Science VASP Entities API
  slug: merkle-science-vasp-entities-api
artifact_total: 7
collections:
- collection_type: open
  name: Merkle Science KYBB (Know Your Blockchain Business) VASP Entities API
  slug: open-merkle-science-vasp-entities-api
common:
- group: other
  href: https://artifacts.apis.io/merkle-science/overlays/merkle-science-kybb-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/merkle-science-kybb-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/merkle-science/security/merkle-science-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/merkle-science-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.merklescience.com/
- group: auth
  href: https://artifacts.apis.io/merkle-science/security/merkle-science-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merkle-science-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://merklescience.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kybb.docs.merklescience.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kybb.docs.merklescience.com/docs/kybb-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://kybb.docs.merklescience.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://kybb.docs.merklescience.com/reference/authentication
- group: auth
  href: https://artifacts.apis.io/merkle-science/authentication/merkle-science-authentication.yml
  title: ''
  type: Authentication
  url: authentication/merkle-science-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.merklescience.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@merklescience.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/merklescience
- group: start
  title: ''
  type: Login
  url: https://kybb.app.merklescience.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.merklescience.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.merklescience.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/merkle-science/llms/merkle-science-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/merkle-science-llms.txt
- group: agent
  href: https://artifacts.apis.io/merkle-science/mcp/merkle-science-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/merkle-science-mcp.yml
- group: agent
  href: https://artifacts.apis.io/merkle-science/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/merkle-science/conventions/merkle-science-conventions.yml
  title: ''
  type: Conventions
  url: conventions/merkle-science-conventions.yml
- group: design
  href: https://artifacts.apis.io/merkle-science/errors/merkle-science-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/merkle-science-problem-types.yml
- group: design
  href: https://artifacts.apis.io/merkle-science/lifecycle/merkle-science-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/merkle-science-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/merkle-science/conformance/merkle-science-conformance.yml
  title: ''
  type: Conformance
  url: conformance/merkle-science-conformance.yml
- group: start
  href: https://artifacts.apis.io/merkle-science/sandbox/merkle-science-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/merkle-science-sandbox.yml
- group: design
  href: https://artifacts.apis.io/merkle-science/data-model/merkle-science-data-model.yml
  title: ''
  type: DataModel
  url: data-model/merkle-science-data-model.yml
- group: agent
  href: https://artifacts.apis.io/merkle-science/well-known/merkle-science-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/merkle-science-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/merkle-science/terms/merkle-science-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/merkle-science-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/merkle-science/privacy/merkle-science-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/merkle-science-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/merkle-science/compliance/merkle-science-compliance.yml
  title: ''
  type: Attestations
  url: compliance/merkle-science-compliance.yml
- group: other
  href: https://artifacts.apis.io/merkle-science/eligibility/merkle-science-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/merkle-science-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/merkle-science/data-license/merkle-science-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/merkle-science-data-license.yml
created: '2026-07-17'
description: Merkle Science is a blockchain analytics and predictive crypto risk platform that helps virtual asset businesses, financial institutions, and government agencies detect fraud, monitor transactions, and stay compliant with AML, KYC, and CFT regulations across 10,000+ crypto assets. Its product suite includes Compass (transaction and wallet monitoring), Tracker (forensic investigation and fund tracing), KYBB / Know Your Blockchain Business (counterparty due diligence and risk intelligence), Onchain Pulse (ecosystem monitoring and token risk scoring), and Institute (compliance training and certification). The public KYBB API exposes off-chain VASP due-diligence data — KYC/AML posture, supported coins and FIAT, permitted activities, regulatory alerts, licensing and legal-entity records, and jurisdictional restrictions. Merkle Science is backed by 500 Global.
image: https://www.merklescience.com/
layout: provider
modified: '2026-07-20'
name: Merkle Science
nav: Providers
network: true
overview: 'Merkle Science publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: VASP Entities API. Tagged areas include Company, Blockchain Analytics, Cryptocurrency, Compliance, and AML.


  The Merkle Science catalog on APIs.io includes 1 Spectral governance ruleset.


  Merkle Science''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, sandbox, and 24 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Merkle Science API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: merkle-science-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 48.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.37
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 50.4
  provenance:
    conformance: derived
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
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/merkle-science/merkle-science-2026-08-07T172608.png
security:
- kind: authentication
  name: Merkle Science Authentication
  slug: merkle-science-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Merkle Science Domain Security
  slug: merkle-science-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Merkle Science Trust Center
  slug: merkle-science-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: Screen a VASP for counterparty due diligence
  slug: merkle-science-vasp-due-diligence
  url: https://artifacts.apis.io/merkle-science/skills/merkle-science-vasp-due-diligence.md
slug: merkle-science
tags:
- Company
- Blockchain Analytics
- Cryptocurrency
- Compliance
- AML
- KYC
- Risk Management
- Fraud Prevention
- Due Diligence
- RegTech
website: https://merklescience.com
---
