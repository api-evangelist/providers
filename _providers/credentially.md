---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 44
  human_in_the_loop: 1
  name: Credentially Agentic Access
  operation_count: 81
  slug: credentially-agentic-access
  summary_line: 81 operations · 44 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Profile's compliance packages management proxy endpoints
  name: Credentially Compliance-packages API
  slug: credentially-compliance-packages-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: DBS check lookup and refresh endpoints
  name: Credentially DBS API
  slug: credentially-dbs-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Dictionary lookup endpoints for custom profile field values
  name: Credentially Dictionary API
  slug: credentially-dictionary-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Automated document data extraction and validation endpoints
  name: Credentially Document Auto-fill API
  slug: credentially-document-auto-fill-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Document management proxy endpoints
  name: Credentially Documents API
  slug: credentially-documents-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Placement data scoped to a specific employee.
  name: Credentially Employee Placements API
  slug: credentially-employee-placements-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Org-scoped jurisdictions a placement can reference (read-only).
  name: Credentially Jurisdictions API
  slug: credentially-jurisdictions-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Org-scoped classifications for placement locations (read-only).
  name: Credentially Location Types API
  slug: credentially-location-types-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Facilities / sites where placements occur. Each belongs to one jurisdiction.
  name: Credentially Locations API
  slug: credentially-locations-api
- baseURL: https://app.credentially.io/webhook-gateway
  baseurl_source: contract
  description: API for fetching metadata
  name: Credentially Meta API
  slug: credentially-meta-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Organisation group member management endpoints
  name: Credentially Organisation Groups API
  slug: credentially-organisation-groups-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Notes attached to a placement — free-text annotations.
  name: Credentially Placement Notes API
  slug: credentially-placement-notes-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Org-scoped roles a placement can reference (e.g. Band 6 RN).
  name: Credentially Placement Roles API
  slug: credentially-placement-roles-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Placement lifecycle proxy endpoints — assignment of an employee to a location + role within the organisation.
  name: Credentially Placements API
  slug: credentially-placements-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Organisation groups proxy endpoints
  name: Credentially Profile Groups API
  slug: credentially-profile-groups-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Profile management proxy endpoints
  name: Credentially Profiles API
  slug: credentially-profiles-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Profile reference status lookup endpoints
  name: Credentially References API
  slug: credentially-references-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Right to work status lookup endpoints
  name: Credentially Right to Work API
  slug: credentially-right-to-work-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Placements scoped to a Kanban stage — board column reads + bulk-move.
  name: Credentially Stage Placements API
  slug: credentially-stage-placements-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Kanban placement stages — per-org column definitions for the placements board.
  name: Credentially Stages API
  slug: credentially-stages-api
- baseURL: https://app.credentially.io/webhook-gateway
  baseurl_source: contract
  description: API for managing webhook callback subscriptions
  name: Credentially Subscriptions API
  slug: credentially-subscriptions-api
artifact_total: 54
asyncapis:
- description: ''
  name: Credentially Webhooks
  slug: credentially-webhooks
collections:
- collection_type: open
  name: Credentially Public Compliance-packages API
  slug: open-credentially-compliance-packages-api
- collection_type: open
  name: Credentially Public Compliance-packages DBS API
  slug: open-credentially-dbs-api
- collection_type: open
  name: Credentially Public Compliance-packages Dictionary API
  slug: open-credentially-dictionary-api
- collection_type: open
  name: Credentially Public Compliance-packages Document Auto-fill API
  slug: open-credentially-document-auto-fill-api
- collection_type: open
  name: Credentially Public Compliance-packages Documents API
  slug: open-credentially-documents-api
- collection_type: open
  name: Credentially Public Compliance-packages Employee Placements API
  slug: open-credentially-employee-placements-api
- collection_type: open
  name: Credentially Public Compliance-packages Jurisdictions API
  slug: open-credentially-jurisdictions-api
- collection_type: open
  name: Credentially Public Compliance-packages Location Types API
  slug: open-credentially-location-types-api
- collection_type: open
  name: Credentially Public Compliance-packages Locations API
  slug: open-credentially-locations-api
- collection_type: open
  name: Credentially Public Compliance-packages Meta API
  slug: open-credentially-meta-api
- collection_type: open
  name: Credentially Public Compliance-packages Organisation Groups API
  slug: open-credentially-organisation-groups-api
- collection_type: open
  name: Credentially Public Compliance-packages Placement Notes API
  slug: open-credentially-placement-notes-api
- collection_type: open
  name: Credentially Public Compliance-packages Placement Roles API
  slug: open-credentially-placement-roles-api
- collection_type: open
  name: Credentially Public Compliance-packages Placements API
  slug: open-credentially-placements-api
- collection_type: open
  name: Credentially Public Compliance-packages Profile Groups API
  slug: open-credentially-profile-groups-api
- collection_type: open
  name: Credentially Public Compliance-packages Profiles API
  slug: open-credentially-profiles-api
- collection_type: open
  name: Credentially Public Compliance-packages References API
  slug: open-credentially-references-api
- collection_type: open
  name: Credentially Public Compliance-packages Right to Work API
  slug: open-credentially-right-to-work-api
- collection_type: open
  name: Credentially Public Compliance-packages Stage Placements API
  slug: open-credentially-stage-placements-api
- collection_type: open
  name: Credentially Public Compliance-packages Stages API
  slug: open-credentially-stages-api
- collection_type: open
  name: Credentially Public Compliance-packages Subscriptions API
  slug: open-credentially-subscriptions-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/credentially/overview
- group: commercial
  href: https://artifacts.apis.io/credentially/plans/credentially-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/credentially-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/credentially/capabilities/credentially-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/credentially-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/credentially/overlays/credentially-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/credentially-gateway-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://credentially.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://credentially.readme.io/reference/getting-started-with-your-api
- group: docs
  title: ''
  type: Documentation
  url: https://credentially.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://credentially.readme.io/reference/getting-started-with-your-api
- group: start
  title: ''
  type: GettingStarted
  url: https://credentially.readme.io/reference/getting-started-with-your-api
- group: operate
  title: ''
  type: Support
  url: https://credentially.my.site.com/s/KnowledgeHub
- group: company
  title: ''
  type: Blog
  url: https://www.credentially.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Credentially
- group: commercial
  title: ''
  type: Pricing
  url: https://www.credentially.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.credentially.io/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://app.credentially.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.credentially.io/terms-policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.credentially.io/terms-policies/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.credentially.io/
- group: auth
  title: ''
  type: Compliance
  url: https://www.credentially.io/security
- group: auth
  href: https://artifacts.apis.io/credentially/authentication/credentially-authentication.yml
  title: ''
  type: Authentication
  url: authentication/credentially-authentication.yml
- group: auth
  href: https://artifacts.apis.io/credentially/security/credentially-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credentially-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/credentially/security/credentially-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/credentially-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/credentially/agentic-access/credentially-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/credentially-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/credentially/mcp/credentially-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/credentially-mcp.yml
- group: agent
  href: https://artifacts.apis.io/credentially/llms/credentially-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/credentially-llms.txt
- group: design
  href: https://artifacts.apis.io/credentially/conformance/credentially-conformance.yml
  title: ''
  type: Conformance
  url: conformance/credentially-conformance.yml
- group: design
  href: https://artifacts.apis.io/credentially/errors/credentially-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/credentially-problem-types.yml
- group: design
  href: https://artifacts.apis.io/credentially/lifecycle/credentially-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/credentially-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/credentially/sandbox/credentially-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/credentially-sandbox.yml
- group: design
  href: https://artifacts.apis.io/credentially/conventions/credentially-conventions.yml
  title: ''
  type: Conventions
  url: conventions/credentially-conventions.yml
- group: design
  href: https://artifacts.apis.io/credentially/data-model/credentially-data-model.yml
  title: ''
  type: DataModel
  url: data-model/credentially-data-model.yml
- group: design
  href: https://artifacts.apis.io/credentially/asyncapi/credentially-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/credentially-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/credentially/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/credentially/terms/credentially-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/credentially-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/credentially/privacy/credentially-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/credentially-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/credentially/compliance/credentially-compliance.yml
  title: ''
  type: Attestations
  url: compliance/credentially-compliance.yml
created: '2026-07-17'
description: Credentially is a UK-founded, healthcare-only onboarding and compliance automation platform used by NHS trusts, private providers, urgent care and clinical staffing agencies in the UK and US. It brings pre-employment checks, DBS and right-to-work validation, primary source verification, credentialing and continuous compliance monitoring onto one platform, cutting the platform-managed steps of onboarding clinical staff from an industry average of around 60 days to as little as 5. The Credentially Public API (OpenAPI 3.1) exposes profiles, placements, documents with OCR auto-fill, DBS checks, references, right-to-work status and compliance packages, with a companion Webhook API for state-change events.
finops:
- has_sources: true
  method: derived
  name: Credentially Finops
  primary_unit: ''
  service_category: ''
  slug: credentially-finops
  template: true
image: https://cdn.prod.website-files.com/67f6367b305814423f88598b/6839b1c0c6313ba54fe9856d_5e3042f6ca409a0e92b09c9e_1231.png
layout: provider
modified: '2026-07-18'
name: Credentially
nav: Providers
network: true
overview: 'Credentially publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Compliance-packages API, DBS API, Dictionary API, and 18 more. Tagged areas include Healthcare, Credentialing, Compliance, Onboarding, and Workforce.


  The Credentially catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Credentially''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Credentially Plans Pricing
  plan_count: 0
  slug: credentially-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Credentially API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 12
  slug: credentially-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 12.1
      score: 22.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.57
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 62.2
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/credentially/credentially-2026-07-25T210710.png
security:
- kind: authentication
  name: Credentially Authentication
  slug: credentially-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Credentially Domain Security
  slug: credentially-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Credentially Trust Center
  slug: credentially-trust-center
  summary_line: ISO/IEC 27001:2022, Cyber Essentials Plus, NHS Data Security and Protection Toolkit (Standards Exceeded), NHS DTAC, GDPR, ICO registered
skill_count: 4
skills:
- name: Assign compliance packages and read check status
  slug: credentially-compliance-monitoring
- name: Upload and verify a profile document
  slug: credentially-document-verification
- name: Onboard a clinician profile
  slug: credentially-onboard-clinician
- name: Subscribe to Credentially webhooks
  slug: credentially-webhooks-subscription
slug: credentially
tags:
- Healthcare
- Credentialing
- Compliance
- Onboarding
- Workforce
- Identity Verification
- Background Checks
- NHS
- Company
website: https://credentially.io/
---
