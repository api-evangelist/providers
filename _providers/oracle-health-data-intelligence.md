---
access_model:
  confidence: high
  label: Bundled with platform licence · System-account request
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Oracle Health Data Intelligence Agentic Access
  operation_count: 2
  slug: oracle-health-data-intelligence-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: 'Oracle Health Data Intelligence is a comprehensive platform that leverages advanced analytics and artificial intelligence to collect and analyze health data from various sources, including electronic '
  name: Oracle Health Data Intelligence
  slug: oracle-health-data-intelligence
- baseURL: https://cernerdemo.api.us-1.healtheintent.com/allergy/v1
  baseurl_source: declared
  description: 'The Populations API from Oracle Health Data Intelligence — population-scoped read access to a patient''s aggregated allergy record within the longitudinal patient record. Two operations, listAllergies '
  name: Oracle Health Data Intelligence Populations API
  phrasing_intents:
  - id: listAllergies
    intent: List a patient's allergies in a population
    question: What allergies does a patient have in a HealtheIntent population?
  - id: getAllergy
    intent: Get one allergy for a patient
    question: How do I look up a single allergy for a patient?
  phrasing_ops: 2
  slug: oracle-health-data-intelligence-populations-api
artifact_total: 17
collections:
- collection_type: open
  name: Oracle Health Data Intelligence - Allergy Populations API
  slug: open-oracle-health-data-intelligence-populations-api
- collection_type: open
  name: Oracle Health Data Intelligence - Allergy API
  slug: open-oracle-health-data-intelligence
common:
- group: design
  href: https://artifacts.apis.io/oracle-health-data-intelligence/rules/oracle-health-data-intelligence-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-health-data-intelligence-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-health-data-intelligence/json-ld/oracle-health-data-intelligence-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-health-data-intelligence-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-health-data-intelligence/vocabulary/oracle-health-data-intelligence-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-health-data-intelligence-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/oracle-health-data-intelligence/hosts/oracle-health-data-intelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-health-data-intelligence-hosts.yml
- group: other
  href: https://artifacts.apis.io/oracle-health-data-intelligence/vendors/oracle-health-data-intelligence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-health-data-intelligence-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.oracle.com/health/whats-new/
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/health/
- group: agent
  href: https://artifacts.apis.io/oracle-health-data-intelligence/agentic-access/oracle-health-data-intelligence-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-health-data-intelligence-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-health-data-intelligence/security/oracle-health-data-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-health-data-intelligence-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-health-data-intelligence/authentication/oracle-health-data-intelligence-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-health-data-intelligence-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.healtheintent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.healtheintent.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.healtheintent.com/api/v1/allergy/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.healtheintent.com/#getting-started
- group: operate
  title: ''
  type: Support
  url: https://community.oracle.com/oraclehealth/group/1423-ignite-apis-community
- group: start
  title: ''
  type: Login
  url: https://cernercentral.com/system-accounts/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.oracle.com/corporate/cloud-compliance/
- group: auth
  href: https://artifacts.apis.io/oracle-health-data-intelligence/security/oracle-health-data-intelligence-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oracle-health-data-intelligence-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oracle-health-data-intelligence/security/oracle-health-data-intelligence-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/oracle-health-data-intelligence-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oracle-health-data-intelligence/security/oracle-health-data-intelligence-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oracle-health-data-intelligence-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/oracle-health-data-intelligence/conformance/oracle-health-data-intelligence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-health-data-intelligence-conformance.yml
- group: design
  href: https://artifacts.apis.io/oracle-health-data-intelligence/errors/oracle-health-data-intelligence-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-health-data-intelligence-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-health-data-intelligence/lifecycle/oracle-health-data-intelligence-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oracle-health-data-intelligence-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/oracle-health-data-intelligence/lifecycle/oracle-health-data-intelligence-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/oracle-health-data-intelligence-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oracle-health-data-intelligence/conventions/oracle-health-data-intelligence-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oracle-health-data-intelligence-conventions.yml
- group: start
  href: https://artifacts.apis.io/oracle-health-data-intelligence/sandbox/oracle-health-data-intelligence-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/oracle-health-data-intelligence-sandbox.yml
- group: design
  href: https://artifacts.apis.io/oracle-health-data-intelligence/components/oracle-health-data-intelligence-components.yml
  title: ''
  type: Components
  url: components/oracle-health-data-intelligence-components.yml
- group: design
  href: https://artifacts.apis.io/oracle-health-data-intelligence/data-model/oracle-health-data-intelligence-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-health-data-intelligence-data-model.yml
- group: agent
  href: https://artifacts.apis.io/oracle-health-data-intelligence/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-health-data-intelligence/plans/oracle-health-data-intelligence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-health-data-intelligence-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-health-data-intelligence/rate-limits/oracle-health-data-intelligence-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-health-data-intelligence-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-health-data-intelligence/finops/oracle-health-data-intelligence-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-health-data-intelligence-finops.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-health-data-intelligence/terms/oracle-health-data-intelligence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-health-data-intelligence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle-health-data-intelligence/compliance/oracle-health-data-intelligence-compliance.yml
  title: ''
  type: Attestations
  url: compliance/oracle-health-data-intelligence-compliance.yml
- group: other
  href: https://artifacts.apis.io/oracle-health-data-intelligence/eligibility/oracle-health-data-intelligence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-health-data-intelligence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle-health-data-intelligence/ai-preferences/oracle-health-data-intelligence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-health-data-intelligence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-health-data-intelligence/data-license/oracle-health-data-intelligence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-health-data-intelligence-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: The Health Data Intelligence APIs are tenant-scoped and need a Cerner Central system account, and the release notes the portal links sit on Cerner Wiki behind a customer login.
  evidence:
  - status: 403
    url: https://wiki.cerner.com/x/SsP5Zg
  - status: 200
    url: https://docs.healtheintent.com/
  reason: customer-only-docs
  state: gated
created: '2025-01-07'
description: 'Oracle Health Data Intelligence, formerly Cerner HealtheIntent, is a tenant-scoped population health platform that aggregates data from electronic health records, claims, genomic sources and patient-generated data into a single longitudinal record per patient, then computes intelligence over it — registries, risk scores, hierarchical condition categories, quality measures and care plans. Its public developer portal documents roughly sixty REST APIs spanning the longitudinal record, data ingestion, analytics and syndication, consumer engagement and clinical intelligence. Access is business-to-business and customer-scoped: an Oracle system account is requested through the Cerner Central portal and granted per-API authorization in the Health Data Intelligence Console, authenticating with a bearer token or two-legged OAuth 1.0a. Oracle publishes no machine-readable contract, no SDKs and, by a documented and reasoned decision, no FHIR APIs for this platform.'
finops:
- has_sources: true
  method: derived
  name: Oracle Health Data Intelligence Finops
  primary_unit: ''
  service_category: ''
  slug: oracle-health-data-intelligence-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oracle-health-data-intelligence.png
json_schemas:
- name: Allergies
  property_count: 3
  slug: oracle-health-data-intelligence-allergies
- name: Allergy
  property_count: 15
  slug: oracle-health-data-intelligence-allergy
jsonld:
- class_count: 4
  name: Oracle Health Data Intelligence Context
  property_count: 23
  slug: oracle-health-data-intelligence-context
layout: provider
modified: '2026-08-27'
name: Oracle Health Data Intelligence
nav: Providers
network: true
overview: 'Oracle Health Data Intelligence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Populations API, and 1 more. Tagged areas include Genomic, Health Records, Healthcare, Population Health, and Longitudinal Record.


  The Oracle Health Data Intelligence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oracle Health Data Intelligence''s developer surface includes pricing, changelog, authentication, documentation, API reference, getting-started guide, support, and 35 more developer resources.'
plans:
- name: Oracle Health Data Intelligence Plans Pricing
  plan_count: 0
  slug: oracle-health-data-intelligence-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Oracle Health Data Intelligence Rate Limits
  slug: oracle-health-data-intelligence-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Oracle Health Data Intelligence API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: oracle-health-data-intelligence-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 12.1
      score: 29.6
      weight: 0.15
    base: 56.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.0
  coverage:
    artifact_dirs: 42
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 66.6
    developer_ergonomics: 54.1
    discoverability: 66.1
    operational_transparency: 40.5
  previous_composite: 59.0
  provenance:
    agentic_access: derived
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/oracle-health-data-intelligence/oracle-health-data-intelligence-2026-06-20T191145.png
security:
- kind: authentication
  name: Oracle Health Data Intelligence Authentication
  slug: oracle-health-data-intelligence-authentication
  summary_line: http/oauth1 · 2 schemes
- kind: domain-security
  name: Oracle Health Data Intelligence Domain Security
  slug: oracle-health-data-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oracle Health Data Intelligence Vulnerability Disclosure
  slug: oracle-health-data-intelligence-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Oracle Health Data Intelligence Trust Center
  slug: oracle-health-data-intelligence-trust-center
  summary_line: HIPAA, HITRUST CSF, SOC 2, ISO/IEC 27001, FedRAMP, PCI DSS
skill_count: 1
skills:
- name: retrieve-patient-allergies
  slug: oracle-health-data-intelligence-retrieve-patient-allergies
  url: https://artifacts.apis.io/oracle-health-data-intelligence/skills/oracle-health-data-intelligence-retrieve-patient-allergies.md
slug: oracle-health-data-intelligence
tags:
- Genomic
- Health Records
- Healthcare
- Population Health
- Longitudinal Record
- Interoperability
- Clinical Data
- Analytics
website: https://www.oracle.com/health/
---
