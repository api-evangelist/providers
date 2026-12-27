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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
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
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Brellium Agentic Access
  operation_count: 17
  slug: brellium-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.brellium.com/v1
  baseurl_source: declared
  description: The Audits API from Brellium — 2 operation(s) for audits.
  name: Brellium Audits API
  slug: brellium-audits-api
- baseURL: https://api.brellium.com/v1
  baseurl_source: declared
  description: The Auth API from Brellium — 1 operation(s) for auth.
  name: Brellium Auth API
  slug: brellium-auth-api
- baseURL: https://api.brellium.com/v1
  baseurl_source: declared
  description: The Coding API from Brellium — 2 operation(s) for coding.
  name: Brellium Coding API
  slug: brellium-coding-api
- baseURL: https://api.brellium.com/v1
  baseurl_source: declared
  description: The Documents API from Brellium — 3 operation(s) for documents.
  name: Brellium Documents API
  slug: brellium-documents-api
- baseURL: https://api.brellium.com/v1
  baseurl_source: declared
  description: The Documents Multiple API from Brellium — 1 operation(s) for documents multiple.
  name: Brellium Documents Multiple API
  slug: brellium-documents-multiple-api
- baseURL: https://api.brellium.com/v1
  baseurl_source: declared
  description: The Link Providers API from Brellium — 1 operation(s) for link providers.
  name: Brellium Link Providers API
  slug: brellium-link-providers-api
- baseURL: https://api.brellium.com/v1
  baseurl_source: declared
  description: The Question Sets API from Brellium — 1 operation(s) for question sets.
  name: Brellium Question Sets API
  slug: brellium-question-sets-api
- baseURL: https://api.brellium.com/v1
  baseurl_source: declared
  description: The Update Audits Flags API from Brellium — 1 operation(s) for update audits flags.
  name: Brellium Update Audits Flags API
  slug: brellium-update-audits-flags-api
- baseURL: https://api.brellium.com/v1
  baseurl_source: declared
  description: The Users API from Brellium — 2 operation(s) for users.
  name: Brellium Users API
  slug: brellium-users-api
artifact_total: 26
asyncapis:
- description: ''
  name: Brellium Webhooks
  slug: brellium-webhooks
collections:
- collection_type: open
  name: Brellium Audits API
  slug: open-brellium-audits-api
- collection_type: open
  name: Brellium Audits Auth API
  slug: open-brellium-auth-api
- collection_type: open
  name: Brellium Audits Coding API
  slug: open-brellium-coding-api
- collection_type: open
  name: Brellium Audits Documents API
  slug: open-brellium-documents-api
- collection_type: open
  name: Brellium Audits Documents Multiple API
  slug: open-brellium-documents-multiple-api
- collection_type: open
  name: Brellium Audits Link Providers API
  slug: open-brellium-link-providers-api
- collection_type: open
  name: Brellium Audits Question Sets API
  slug: open-brellium-question-sets-api
- collection_type: open
  name: Brellium Audits Update Audits Flags API
  slug: open-brellium-update-audits-flags-api
- collection_type: open
  name: Brellium Audits Users API
  slug: open-brellium-users-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.brellium.com/
- group: other
  href: https://artifacts.apis.io/brellium/capabilities/brellium-capability-edges.yml
  title: Brellium Business Capability Map
  type: CapabilityMap
  url: capabilities/brellium-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/brellium/agentic-access/brellium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brellium-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/brellium/security/brellium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brellium-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/brellium/authentication/brellium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brellium-authentication.yml
- group: agent
  href: https://artifacts.apis.io/brellium/mcp/brellium-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/brellium-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brellium/llms/brellium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brellium-llms.txt
- group: design
  href: https://artifacts.apis.io/brellium/errors/brellium-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brellium-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brellium/conventions/brellium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brellium-conventions.yml
- group: design
  href: https://artifacts.apis.io/brellium/lifecycle/brellium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brellium-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brellium/conformance/brellium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brellium-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.brellium.com/security
- group: auth
  href: https://artifacts.apis.io/brellium/security/brellium-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brellium-trust-center.yml
- group: design
  href: https://artifacts.apis.io/brellium/data-model/brellium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brellium-data-model.yml
- group: operate
  href: https://artifacts.apis.io/brellium/changelog/brellium-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brellium-changelog.yml
- group: design
  href: https://artifacts.apis.io/brellium/asyncapi/brellium-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/brellium-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/brellium/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/brellium/overlays/brellium-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brellium-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://brellium-ai.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://brellium-ai.readme.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://brellium-ai.readme.io/reference/post_auth
- group: start
  title: ''
  type: GettingStarted
  url: https://brellium-ai.readme.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.brellium.com/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@brellium.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brellium.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brellium.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/brellium/terms/brellium-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brellium-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brellium/privacy/brellium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brellium-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brellium/compliance/brellium-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brellium-compliance.yml
- group: other
  href: https://artifacts.apis.io/brellium/eligibility/brellium-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brellium-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/brellium/data-license/brellium-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brellium-data-license.yml
created: '2026-07-17'
description: Brellium is an AI-powered clinical compliance platform for healthcare organizations. Its clinical AI audits 100% of a provider's clinical documentation and medical coding across every patient visit, checking notes against payor, clinical-quality, and billing requirements to catch compliance risks before they become clawbacks and to surface earned-but-unbilled revenue. It flags issues such as inaccurate MDM/E&M coding, cloned notes, and inconsistent session lengths, and gives clinical teams instant correction guidance. Brellium serves tech-enabled clinics, behavioral health, ABA, hospice, and digital-health providers, and exposes a REST API so platforms can embed chart-review and coding audits directly into their EMR or telehealth workflows.
image: https://brellium.com/og-image.png?v=3
layout: provider
modified: '2026-07-18'
name: Brellium
nav: Providers
network: true
overview: 'Brellium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Audits API, Auth API, Coding API, and 6 more. Tagged areas include Company, Healthcare, Clinical Compliance, Clinical Documentation, and Medical Coding.


  The Brellium catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Brellium''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, engineering blog, support, and 24 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Brellium API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: brellium-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.94
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 50.6
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/brellium/brellium-2026-07-25T203751.png
security:
- kind: authentication
  name: Brellium Authentication
  slug: brellium-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Brellium Domain Security
  slug: brellium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Brellium Trust Center
  slug: brellium-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II, HIPAA
skill_count: 2
skills:
- name: Review coding (E&M / CPT / ICD) evaluations
  slug: brellium-coding-review
  url: https://artifacts.apis.io/brellium/skills/brellium-coding-review.md
- name: Submit a clinical document and retrieve its audit
  slug: brellium-submit-and-audit
  url: https://artifacts.apis.io/brellium/skills/brellium-submit-and-audit.md
slug: brellium
tags:
- Company
- Healthcare
- Clinical Compliance
- Clinical Documentation
- Medical Coding
- Audit
- Behavioral Health
- Digital Health
website: https://www.brellium.com/
---
