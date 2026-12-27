---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://clinicalauditai.com/api/v1
  baseurl_source: declared
  description: Audit generation and retrieval
  name: ClinicalAuditAI Audits API
  slug: clinicalauditai-audits-api
- baseURL: https://clinicalauditai.com/api/v1
  baseurl_source: declared
  description: Client notification and webhook configuration
  name: ClinicalAuditAI Client Settings API
  slug: clinicalauditai-client-settings-api
- baseURL: https://clinicalauditai.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: API health checks
  name: ClinicalAuditAI Health API
  slug: clinicalauditai-health-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/clinicalauditai/capabilities/clinicalauditai-capability-edges.yml
  title: ClinicalAuditAI Business Capability Map
  type: CapabilityMap
  url: capabilities/clinicalauditai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/clinicalauditai/plans/clinicalauditai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clinicalauditai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/clinicalauditai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clinicalauditai/data-model/clinicalauditai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clinicalauditai-data-model.yml
- group: design
  href: https://artifacts.apis.io/clinicalauditai/errors/clinicalauditai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clinicalauditai-problem-types.yml
- group: other
  href: https://artifacts.apis.io/clinicalauditai/hosts/clinicalauditai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clinicalauditai-hosts.yml
- group: other
  href: https://artifacts.apis.io/clinicalauditai/vendors/clinicalauditai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clinicalauditai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clinicalauditai/security/clinicalauditai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clinicalauditai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clinicalauditai.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.clinicalauditai.com/api-audit-on-the-go.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clinicalauditai.com/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clinicalauditai.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clinicalauditai.com/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://www.clinicalauditai.com/contact
- group: commercial
  href: https://artifacts.apis.io/clinicalauditai/terms/clinicalauditai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clinicalauditai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clinicalauditai/privacy/clinicalauditai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clinicalauditai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clinicalauditai/eligibility/clinicalauditai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clinicalauditai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clinicalauditai/data-license/clinicalauditai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clinicalauditai-data-license.yml
created: '2026-10-05'
description: ClinicalAuditAI provides an API that automates the generation of clinical audit reports for CROs, sponsors, hospitals and quality assurance teams. Using a provisioned X‑API‑Key, clients can submit source data, receive structured audit results, PDF reports, and webhook notifications. The service aims to reduce audit preparation time, improve compliance scoring, and streamline inspection readiness across the healthcare research lifecycle.
layout: provider
modified: '2026-10-05'
name: ClinicalAuditAI
nav: Providers
network: true
overview: 'ClinicalAuditAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Audits API, Client Settings API, and Health API. Tagged areas include Company, Healthcare, Clinical Audits, and Automation.


  The ClinicalAuditAI catalog on APIs.io includes 1 Spectral governance ruleset.


  ClinicalAuditAI''s developer surface includes documentation, pricing, support, and 15 more developer resources.'
plans:
- name: ClinicalAuditAI Plans Pricing
  plan_count: 2
  slug: clinicalauditai-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: ClinicalAuditAI API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 5
    warn: 1
  slug: clinicalauditai-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.25
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.5
    catalog_earned_first_party: 8.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 13.6
    contract_quality: 53.1
    developer_ergonomics: 15.7
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 33.3
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clinicalauditai/clinicalauditai-2026-11-03T124433.png
security:
- kind: domain-security
  name: ClinicalAuditAI Domain Security
  slug: clinicalauditai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: clinicalauditai-create-and-retrieve-audit
  slug: clinicalauditai-create-and-retrieve-audit
  url: https://artifacts.apis.io/clinicalauditai/skills/clinicalauditai-create-and-retrieve-audit.md
slug: clinicalauditai
tags:
- Company
- Healthcare
- Clinical Audits
- Automation
website: https://www.clinicalauditai.com
---
