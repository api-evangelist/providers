---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SMART Health IT Agentic Access
  operation_count: 15
  slug: smarthealthit-agentic-access
  summary_line: 15 operations · 1 acting
api_count: 1
apis:
- description: Specification for issuing and verifying tamper-evident clinical records - vaccination history, lab results, and insurance cards - as signed JWS payloads carried in QR codes or files. Issuers expose th
  name: SMART Health Cards Framework
  slug: smarthealthit-health-cards-framework
- baseURL: https://r4.smarthealthit.org
  baseurl_source: declared
  description: FHIR Bulk Data $export operations on the reference Bulk Data server.
  name: SMART Health IT Bulk Data API
  slug: smarthealthit-bulk-data-api
- baseURL: https://r4.smarthealthit.org
  baseurl_source: declared
  conformant_ops: 7
  description: Observations, conditions, medications, encounters, allergies, and immunizations.
  name: SMART Health IT Clinical Records API
  slug: smarthealthit-clinical-records-api
- baseURL: https://r4.smarthealthit.org
  baseurl_source: declared
  conformant_ops: 1
  description: Server capability discovery.
  name: SMART Health IT Conformance API
  slug: smarthealthit-conformance-api
- baseURL: https://r4.smarthealthit.org
  baseurl_source: declared
  conformant_ops: 1
  description: Synthetic patient demographic records.
  name: SMART Health IT Patients API
  slug: smarthealthit-patients-api
- baseURL: https://r4.smarthealthit.org
  baseurl_source: declared
  description: OAuth 2.0 authorization endpoints on the SMART App Launcher.
  name: SMART Health IT SMART App Launch API
  slug: smarthealthit-smart-app-launch-api
artifact_total: 20
collections:
- collection_type: open
  name: SMART Health IT Sandbox FHIR APIs Bulk Data API
  slug: open-smarthealthit-bulk-data-api
- collection_type: open
  name: SMART Health IT Sandbox FHIR APIs Bulk Data Clinical Records API
  slug: open-smarthealthit-clinical-records-api
- collection_type: open
  name: SMART Health IT Sandbox FHIR APIs Bulk Data Conformance API
  slug: open-smarthealthit-conformance-api
- collection_type: open
  name: SMART Health IT Sandbox FHIR APIs Bulk Data Patients API
  slug: open-smarthealthit-patients-api
- collection_type: open
  name: SMART Health IT Sandbox FHIR APIs Bulk Data SMART App Launch API
  slug: open-smarthealthit-smart-app-launch-api
- collection_type: open
  name: SMART Health IT Sandbox FHIR APIs
  slug: open-smarthealthit
common:
- group: other
  href: https://artifacts.apis.io/smarthealthit/capabilities/smarthealthit-capability-edges.yml
  title: SMART Health IT Business Capability Map
  type: CapabilityMap
  url: capabilities/smarthealthit-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://smarthealthit.org/category/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://smarthealthit.org/feed/
- group: agent
  href: https://artifacts.apis.io/smarthealthit/agentic-access/smarthealthit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smarthealthit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smarthealthit/security/smarthealthit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smarthealthit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smarthealthit/security/smarthealthit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smarthealthit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smarthealthit/authentication/smarthealthit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smarthealthit-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://smarthealthit.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.smarthealthit.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smart-on-fhir
- group: docs
  title: ''
  type: Specification
  url: https://hl7.org/fhir/smart-app-launch/
- group: commercial
  href: https://artifacts.apis.io/smarthealthit/plans/smarthealthit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smarthealthit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smarthealthit/rate-limits/smarthealthit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smarthealthit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smarthealthit/finops/smarthealthit-finops.yml
  title: ''
  type: FinOps
  url: finops/smarthealthit-finops.yml
created: '2026-07-11'
description: SMART Health IT is the open standards and open source project run by the Computational Health Informatics Program at Boston Children's Hospital and Harvard Medical School that defines SMART on FHIR - the OAuth 2.0-based SMART App Launch framework that lets patient-facing and clinician-facing apps plug into any EHR and read clinical records over FHIR. The project publishes the HL7 SMART App Launch and FHIR Bulk Data specifications, the SMART Health Cards and SMART Health Links verifiable clinical data frameworks, open source client libraries, and free public sandboxes - an open FHIR R4 server loaded with synthetic patient records, the SMART App Launcher for simulating EHR and patient portal launches, and a reference Bulk Data server for testing system-level export.
finops:
- has_sources: true
  method: generated
  name: SMART Health IT Finops
  primary_unit: ''
  service_category: Healthcare Interoperability
  slug: smarthealthit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smarthealthit.png
layout: provider
modified: '2026-10-06'
name: SMART Health IT
nav: Providers
network: true
overview: 'SMART Health IT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bulk Data API, Clinical Records API, Conformance API, and 3 more. Tagged areas include SMART on FHIR, FHIR, Health IT, EHR Integration, and Clinical Data.


  The SMART Health IT catalog on APIs.io includes 1 Spectral governance ruleset.


  SMART Health IT''s developer surface includes engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: SMART Health IT Plans Pricing
  plan_count: 1
  slug: smarthealthit-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: SMART Health IT Rate Limits
  slug: smarthealthit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: SMART Health IT API Rules
  rule_count: 69
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 2
  slug: smarthealthit-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 12.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.65
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 52.4
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smarthealthit/smarthealthit-2026-09-02T155918.png
security:
- kind: authentication
  name: SMART Health IT Authentication
  slug: smarthealthit-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SMART Health IT Domain Security
  slug: smarthealthit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SMART Health IT Vulnerability Disclosure
  slug: smarthealthit-vulnerability-disclosure
  summary_line: no policy recorded
slug: smarthealthit
tags:
- SMART on FHIR
- FHIR
- Health IT
- EHR Integration
- Clinical Data
- Clinical Records
- Patient Facing
- Open Standard
- Interoperability
website: https://smarthealthit.org
---
