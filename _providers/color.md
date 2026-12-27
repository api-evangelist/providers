---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - sandbox
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 40.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.color.com/api/v1/external
  baseurl_source: declared
  description: Eligibility entries and eligibility-file uploads for a population.
  name: Color Eligibility API
  phrasing_intents:
  - id: eligibility_entries_list
    intent: List eligibility entries
    question: Which people are eligible for a test in a given population?
  - id: eligibility_entries_create
    intent: Add an eligibility entry
    question: How do I add a person to a testing eligibility population?
  - id: eligibility_entries_read
    intent: Get an eligibility entry
    question: Has a particular person been added to a testing eligibility population?
  - id: eligibility_entries_update
    intent: Update an eligibility entry
    question: Can I change the testing cadence on an existing eligibility entry?
  phrasing_ops: 4
  slug: color-eligibility-api
- baseURL: https://api.color.com/api/v1/external
  baseurl_source: declared
  description: 'Read-side queries across a population: participants, results, samples, self-reported results.'
  name: Color Populations API
  phrasing_intents:
  - id: populations_eligibility_list
    intent: Upload a population's eligibility list
    question: How do I upload the list of people eligible for a testing population?
  - id: populations_participants_list
    intent: List participants in a population
    question: Which participants have been enrolled in a population?
  - id: populations_results_list
    intent: List test results for a population
    question: What test results have been released for a population?
  - id: populations_samples_list
    intent: List samples collected for a population
    question: Which samples have been collected for a population?
  - id: populations_samples_read
    intent: Get a sample by barcode
    question: What is the status of a specific test kit sample?
  - id: populations_self_reported_results_list
    intent: List self-reported results for a population
    question: What self-reported test results have been submitted for a population?
  phrasing_ops: 6
  slug: color-populations-api
- baseURL: https://api.color.com/api/v1/external
  baseurl_source: declared
  description: 'Lab/LIMS sample lifecycle: accession, result reporting, destruction.'
  name: Color Samples API
  phrasing_intents:
  - id: postSamplesBySampleBarcodeAccession
    intent: Record a sample's arrival at the lab
    question: How do I mark a test sample as arrived in the lab?
  - id: postSamplesBySampleBarcodeResults
    intent: Record a sample's test result
    question: How do I report a positive or negative test result for a sample?
  - id: postSamplesBySampleBarcodeDestroy
    intent: Record destruction of an unapproved sample
    question: How do I record that an unapproved sample was destroyed?
  phrasing_ops: 3
  slug: color-samples-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/color/rate-limits/color-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/color-rate-limits.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/color
- group: other
  title: ''
  type: Interoperability
  url: https://www.redoxengine.com/healthcare-product/color/
- group: other
  href: https://artifacts.apis.io/color/capabilities/color-capability-edges.yml
  title: Color Business Capability Map
  type: CapabilityMap
  url: capabilities/color-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/color/overlays/color-external-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/color-external-api-v1-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/color/security/color-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/color-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.color.com/
- group: design
  href: https://artifacts.apis.io/color/conformance/color-conformance.yml
  title: ''
  type: Conformance
  url: conformance/color-conformance.yml
- group: auth
  href: https://artifacts.apis.io/color/security/color-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/color-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/color/security/color-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/color-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/color/security/color-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/color-vulnerability-disclosure.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.color.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.color.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.color.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.color.com/docs/getting-started-with-color-apis
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.color.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://color.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/color
- group: start
  title: ''
  type: SignUp
  url: https://home.color.com/sign-in
- group: operate
  title: ''
  type: Support
  url: https://color.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://color.com/policies/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://color.com/policies/privacy
- group: company
  title: ''
  type: Website
  url: https://www.color.com
- group: auth
  href: https://artifacts.apis.io/color/authentication/color-authentication.yml
  title: ''
  type: Authentication
  url: authentication/color-authentication.yml
- group: design
  href: https://artifacts.apis.io/color/conventions/color-conventions.yml
  title: ''
  type: Conventions
  url: conventions/color-conventions.yml
- group: design
  href: https://artifacts.apis.io/color/conventions/color-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/color-conventions.yml
- group: design
  href: https://artifacts.apis.io/color/errors/color-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/color-problem-types.yml
- group: design
  href: https://artifacts.apis.io/color/data-model/color-data-model.yml
  title: ''
  type: DataModel
  url: data-model/color-data-model.yml
- group: design
  href: https://artifacts.apis.io/color/lifecycle/color-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/color-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/color/changelog/color-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/color-changelog.yml
- group: start
  href: https://artifacts.apis.io/color/sandbox/color-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/color-sandbox.yml
- group: build
  href: https://artifacts.apis.io/color/packages/color-packages.yml
  title: ''
  type: Packages
  url: packages/color-packages.yml
- group: commercial
  href: https://artifacts.apis.io/color/plans/color-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/color-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/color/mcp/color-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/color-mcp.yml
- group: agent
  href: https://artifacts.apis.io/color/llms/color-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/color-llms.txt
- group: agent
  href: https://artifacts.apis.io/color/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/color/terms/color-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/color-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/color/privacy/color-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/color-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/color/eligibility/color-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/color-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/color/ai-preferences/color-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/color-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/color/data-license/color-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/color-data-license.yml
created: '2026-07-17'
description: Color Health is an oncologist-led virtual cancer care company that provides screening, early detection, diagnosis, treatment guidance, and survivorship support to employers, health plans, unions, consultants, and public-sector organizations. Originally founded as a genomics testing company (Color Genomics), Color now operates a virtual clinical platform combining at-home testing kits, preventive health programs, and AI-assisted cancer care. For integration partners Color publishes an External API V1 at api.color.com/api/v1/external — 13 operations across eligibility entries, population reporting (participants, samples, results, self-reported results) and a lab/LIMS sample lifecycle — documented at docs.color.com/reference, alongside SAML-based SSO and SFTP/PGP file transfer for eligibility, claims, and member-event data.
finops:
- has_sources: true
  method: derived
  name: Color Finops
  primary_unit: ''
  service_category: ''
  slug: color-finops
  template: true
image: https://www.color.com/wp-content/uploads/2021/02/Wordmark_Color_RGB.png
layout: provider
modified: '2026-08-15'
name: Color
nav: Providers
network: true
overview: 'Color publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Eligibility API, Populations API, and Samples API. Tagged areas include Company, Health, Healthcare, Genomics, and Oncology.


  The Color catalog on APIs.io includes 1 Spectral governance ruleset.


  Color''s developer surface includes documentation, API reference, getting-started guide, changelog, engineering blog, signup flow, support, and 34 more developer resources.'
plans:
- name: Color Plans Pricing
  plan_count: 0
  slug: color-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Color Rate Limits
  slug: color-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Color API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 1
  slug: color-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 12.1
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.33
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 53.3
    developer_ergonomics: 51.7
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 47.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/color/color-2026-07-25T210056.png
security:
- kind: authentication
  name: Color Authentication
  slug: color-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Color Domain Security
  slug: color-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Color Vulnerability Disclosure
  slug: color-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Color Trust Center
  slug: color-trust-center
  summary_line: SOC 2, SOC 2 Type II, HIPAA, ISO 27001:2013, CSA STAR, CCPA, FISMA Moderate
skill_count: 4
skills:
- name: Manage Color eligibility entries one at a time
  slug: color-eligibility-entry-management
  url: https://artifacts.apis.io/color/skills/color-eligibility-entry-management.md
- name: Upload a Color eligibility file
  slug: color-eligibility-upload
  url: https://artifacts.apis.io/color/skills/color-eligibility-upload.md
- name: Report lab sample events to Color (LIMS integration)
  slug: color-lab-sample-lifecycle
  url: https://artifacts.apis.io/color/skills/color-lab-sample-lifecycle.md
- name: Pull participant, sample and result data for a Color population
  slug: color-population-reporting
  url: https://artifacts.apis.io/color/skills/color-population-reporting.md
slug: color
tags:
- Company
- Health
- Healthcare
- Genomics
- Oncology
- Cancer Care
- Preventive Health
- Eligibility
- Virtual Care
- Diagnostics
- Laboratory
- Employee Benefits
website: https://www.color.com
---
