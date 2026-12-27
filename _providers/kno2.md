---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Kno2 Agentic Access
  operation_count: 12
  slug: kno2-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- description: HL7 FHIR (DSTU3/R4) resource query and retrieval at scale, including USCDI data classes and patient demographic search, brokered through Kno2's gateway to Carequality and national FHIR endpoints. MODE
  name: Kno2 FHIR API
  slug: kno2-fhir-api
- description: On-demand patient record location and retrieval across national networks - Kno2's private network, Carequality, eHealth Exchange, and TEFCA (Kno2 is a designated QHIN). Find a patient, query participa
  name: Kno2 Patient Record Query API
  slug: kno2-record-query-api
- baseURL: https://{subscription}.kno2fy.com
  baseurl_source: declared
  description: Upload, retrieve, and mark clinical document attachments.
  name: Kno2 Attachments API
  slug: kno2-attachments-api
- baseURL: https://{subscription}.kno2fy.com
  baseurl_source: declared
  description: OAuth2 client-credentials token issuance.
  name: Kno2 Authentication API
  slug: kno2-authentication-api
- baseURL: https://{subscription}.kno2fy.com
  baseurl_source: declared
  description: Validate Direct addresses and list document types.
  name: Kno2 Directory API
  slug: kno2-directory-api
- baseURL: https://{subscription}.kno2fy.com
  baseurl_source: declared
  description: RECEIVE surface - search, retrieve, and process inbound messages.
  name: Kno2 Intake API
  slug: kno2-intake-api
- baseURL: https://{subscription}.kno2fy.com
  baseurl_source: declared
  description: SEND surface - draft, populate, attach, and send messages.
  name: Kno2 Messaging API
  slug: kno2-messaging-api
artifact_total: 22
collections:
- collection_type: open
  name: Kno2 Communication Attachments API
  slug: open-kno2-attachments-api
- collection_type: open
  name: Kno2 Communication Attachments Authentication API
  slug: open-kno2-authentication-api
- collection_type: open
  name: Kno2 Communication Attachments Directory API
  slug: open-kno2-directory-api
- collection_type: open
  name: Kno2 Communication Attachments Intake API
  slug: open-kno2-intake-api
- collection_type: open
  name: Kno2 Communication Attachments Messaging API
  slug: open-kno2-messaging-api
- collection_type: open
  name: Kno2 Communication API
  slug: open-kno2
common:
- group: other
  href: https://artifacts.apis.io/kno2/capabilities/kno2-capability-edges.yml
  title: Kno2 Business Capability Map
  type: CapabilityMap
  url: capabilities/kno2-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Kno2/Kno2.ApiTestClient/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Kno2/Kno2.ApiTestClient/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/kno2/agentic-access/kno2-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kno2-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kno2/security/kno2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kno2-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kno2/authentication/kno2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kno2-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kno2
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kno2
- group: company
  title: ''
  type: Website
  url: https://kno2.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kno2.com
- group: commercial
  href: https://artifacts.apis.io/kno2/plans/kno2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kno2-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kno2/rate-limits/kno2-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kno2-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kno2/finops/kno2-finops.yml
  title: ''
  type: FinOps
  url: finops/kno2-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.kno2.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.kno2.com
- group: operate
  title: ''
  type: Support
  url: https://kno2.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://kno2.com/resources/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kno2.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kno2.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://kno2.com/request-a-demo/
- group: build
  href: https://artifacts.apis.io/kno2/packages/kno2-packages.yml
  title: ''
  type: Packages
  url: packages/kno2-packages.yml
- group: agent
  href: https://artifacts.apis.io/kno2/mcp/kno2-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kno2-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kno2/llms/kno2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kno2-llms.txt
- group: other
  href: https://artifacts.apis.io/kno2/overlays/kno2-attachments-api-overlay.yaml
  title: Attachments overlay
  type: Overlay
  url: overlays/kno2-attachments-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kno2/overlays/kno2-authentication-api-overlay.yaml
  title: Authentication overlay
  type: Overlay
  url: overlays/kno2-authentication-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kno2/overlays/kno2-directory-api-overlay.yaml
  title: Directory overlay
  type: Overlay
  url: overlays/kno2-directory-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kno2/overlays/kno2-intake-api-overlay.yaml
  title: Intake overlay
  type: Overlay
  url: overlays/kno2-intake-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kno2/overlays/kno2-messaging-api-overlay.yaml
  title: Messaging overlay
  type: Overlay
  url: overlays/kno2-messaging-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/kno2/conformance/kno2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kno2-conformance.yml
- group: design
  href: https://artifacts.apis.io/kno2/errors/kno2-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kno2-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kno2/lifecycle/kno2-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kno2-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kno2.com
- group: design
  href: https://artifacts.apis.io/kno2/conventions/kno2-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kno2-conventions.yml
- group: design
  href: https://artifacts.apis.io/kno2/data-model/kno2-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kno2-data-model.yml
- group: agent
  href: https://artifacts.apis.io/kno2/skills/kno2-send-a-message.md
  title: Send a message via Kno2 Direct Secure Messaging
  type: AgentSkill
  url: skills/kno2-send-a-message.md
- group: agent
  href: https://artifacts.apis.io/kno2/skills/kno2-process-inbound-message.md
  title: Process an inbound Kno2 message
  type: AgentSkill
  url: skills/kno2-process-inbound-message.md
- group: commercial
  href: https://artifacts.apis.io/kno2/terms/kno2-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kno2-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kno2/privacy/kno2-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kno2-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kno2/eligibility/kno2-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kno2-eligibility.yml
created: '2026-07-12'
description: Kno2 provides Interoperability as a Service for healthcare - a single Communication API to SEND, RECEIVE, and FIND patient information across the healthcare ecosystem. One connection reaches Direct Secure Messaging, clinical document exchange, HL7 FHIR resources, HL7 V2.x, cloud fax, and national record location and retrieval through Kno2's private network, Carequality, eHealth Exchange, and TEFCA (Kno2 is a federally designated QHIN). API access is partner/enterprise gated - integrators are provisioned a per-subscription tenant host with OAuth2 client-credentials keys and an IP allowlist; a staging sandbox is available through the Kno2 Developer Program.
finops:
- has_sources: true
  method: generated
  name: Kno2 Finops
  primary_unit: ''
  service_category: Healthcare Interoperability
  slug: kno2-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kno2.png
layout: provider
modified: '2026-08-14'
name: Kno2
nav: Providers
network: true
overview: 'Kno2 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Attachments API, Authentication API, Directory API, and 4 more. Tagged areas include Interoperability, Clinical Records, Health Information Exchange, Direct Secure Messaging, and FHIR.


  The Kno2 catalog on APIs.io includes 1 Spectral governance ruleset.


  Kno2''s developer surface includes authentication, documentation, API reference, support, engineering blog, signup flow, and 33 more developer resources.'
plans:
- name: Kno2 Plans Pricing
  plan_count: 2
  slug: kno2-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 3
  name: Kno2 Rate Limits
  slug: kno2-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Kno2 API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: kno2-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    - against: base
      contribution: -4.17
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.54
  coverage:
    artifact_dirs: 31
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 56.4
    developer_ergonomics: 30.8
    discoverability: 73.2
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 0.0
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kno2/kno2-2026-07-25T224009.png
security:
- kind: authentication
  name: Kno2 Authentication
  slug: kno2-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Kno2 Domain Security
  slug: kno2-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Process an inbound Kno2 message
  slug: kno2-process-inbound-message
  url: https://artifacts.apis.io/kno2/skills/kno2-process-inbound-message.md
- name: Send a message via Kno2 Direct Secure Messaging
  slug: kno2-send-a-message
  url: https://artifacts.apis.io/kno2/skills/kno2-send-a-message.md
slug: kno2
tags:
- Interoperability
- Clinical Records
- Health Information Exchange
- Direct Secure Messaging
- FHIR
- Clinical Documents
- Patient Records
- Healthcare
- HIE
- Care Coordination
- QHIN
- TEFCA
- Carequality
website: https://kno2.com
---
