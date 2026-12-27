---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Intelerad Agentic Access
  operation_count: 15
  slug: intelerad-agentic-access
  summary_line: 15 operations · 10 acting
api_count: 1
apis:
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: The HL7 API from Intelerad — 1 operation(s) for hl7.
  name: Intelerad HL7 API
  slug: intelerad-hl7-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: The Namespace API from Intelerad — 1 operation(s) for namespace.
  name: Intelerad Namespace API
  slug: intelerad-namespace-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: The Order API from Intelerad — 2 operation(s) for order.
  name: Intelerad Order API
  slug: intelerad-order-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: The Patient API from Intelerad — 2 operation(s) for patient.
  name: Intelerad Patient API
  slug: intelerad-patient-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: The Report API from Intelerad — 1 operation(s) for report.
  name: Intelerad Report API
  slug: intelerad-report-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: The Session API from Intelerad — 2 operation(s) for session.
  name: Intelerad Session API
  slug: intelerad-session-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: The Storage API from Intelerad — 1 operation(s) for storage.
  name: Intelerad Storage API
  slug: intelerad-storage-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: The Study API from Intelerad — 4 operation(s) for study.
  name: Intelerad Study API
  slug: intelerad-study-api
- baseURL: https://access.dicomgrid.com/api/v3
  baseurl_source: declared
  description: The Webhook API from Intelerad — 1 operation(s) for webhook.
  name: Intelerad Webhook API
  slug: intelerad-webhook-api
artifact_total: 26
collections:
- collection_type: open
  name: InteleShare / Ambra v3 Services API (Modeled) HL7 API
  slug: open-intelerad-hl7-api
- collection_type: open
  name: InteleShare / Ambra v3 Services API (Modeled) HL7 Namespace API
  slug: open-intelerad-namespace-api
- collection_type: open
  name: InteleShare / Ambra v3 Services API (Modeled) HL7 Order API
  slug: open-intelerad-order-api
- collection_type: open
  name: InteleShare / Ambra v3 Services API (Modeled) HL7 Patient API
  slug: open-intelerad-patient-api
- collection_type: open
  name: InteleShare / Ambra v3 Services API (Modeled) HL7 Report API
  slug: open-intelerad-report-api
- collection_type: open
  name: InteleShare / Ambra v3 Services API (Modeled) HL7 Session API
  slug: open-intelerad-session-api
- collection_type: open
  name: InteleShare / Ambra v3 Services API (Modeled) HL7 Storage API
  slug: open-intelerad-storage-api
- collection_type: open
  name: InteleShare / Ambra v3 Services API (Modeled) HL7 Study API
  slug: open-intelerad-study-api
- collection_type: open
  name: InteleShare / Ambra v3 Services API (Modeled) HL7 Webhook API
  slug: open-intelerad-webhook-api
common:
- group: other
  href: https://artifacts.apis.io/intelerad/capabilities/intelerad-capability-edges.yml
  title: Intelerad Business Capability Map
  type: CapabilityMap
  url: capabilities/intelerad-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.intelerad.com/en/feed/
- group: agent
  href: https://artifacts.apis.io/intelerad/agentic-access/intelerad-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intelerad-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/intelerad/security/intelerad-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intelerad-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/intelerad/security/intelerad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intelerad-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/intelerad/authentication/intelerad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intelerad-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/intelerad-medical-systems
- group: company
  title: ''
  type: Website
  url: https://www.intelerad.com/
- group: docs
  title: ''
  type: Documentation
  url: https://access.dicomgrid.com/api/v3/api.html
- group: commercial
  href: https://artifacts.apis.io/intelerad/plans/intelerad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intelerad-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/intelerad/rate-limits/intelerad-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intelerad-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/intelerad/finops/intelerad-finops.yml
  title: ''
  type: FinOps
  url: finops/intelerad-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.intelerad.com/en/blog/
- group: other
  href: https://artifacts.apis.io/intelerad/compliance/intelerad-compliance.yml
  title: ''
  type: Attestations
  url: compliance/intelerad-compliance.yml
created: '2026-07-05'
description: Intelerad Medical Systems is an enterprise medical imaging company whose platform spans diagnostic PACS (IntelePACS), the InteleViewer / zero-footprint web viewer, a vendor-neutral archive (VNA), and the cloud image-exchange platform InteleShare - the product formed after Intelerad acquired Ambra Health (Ambra Image Exchange) in 2021. The InteleShare / Ambra platform exposes a documented public "v3 Services" REST-like API plus a Storage API for programmatically managing DICOM studies, patients, orders, reports, HL7 message flows, routing, and multi-tenant namespaces. Integration is built on medical-imaging interoperability standards - DICOM and DICOMweb (WADO / QIDO / STOW), HL7 v2 (ORM, ORU, ADT), and FHIR - with a Gateway that routes DICOM and HL7 between on-premise systems and the cloud, plus EHR/RIS integrations (Epic, Cerner, Athena). Core PACS/RIS APIs are partner- and contract-gated; the InteleShare / Ambra v3 API is the publicly documented developer surface.
finops:
- has_sources: true
  method: generated
  name: Intelerad Finops
  primary_unit: ''
  service_category: Healthcare Imaging Platform
  slug: intelerad-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intelerad.png
layout: provider
modified: '2026-10-06'
name: Intelerad
nav: Providers
network: true
overview: 'Intelerad publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including HL7 API, Namespace API, Order API, and 6 more. Tagged areas include Medical Imaging, PACS, Enterprise Imaging, Radiology, and DICOM.


  The Intelerad catalog on APIs.io includes 1 Spectral governance ruleset.


  Intelerad''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Intelerad Plans Pricing
  plan_count: 1
  slug: intelerad-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Intelerad Rate Limits
  slug: intelerad-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Intelerad API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: intelerad-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 12.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.06
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/intelerad/intelerad-2026-07-25T222644.png
security:
- kind: authentication
  name: Intelerad Authentication
  slug: intelerad-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Intelerad Domain Security
  slug: intelerad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Intelerad Trust Center
  slug: intelerad-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: intelerad
tags:
- Medical Imaging
- PACS
- Enterprise Imaging
- Radiology
- DICOM
- DICOMweb
- HL7
- FHIR
- Healthcare
- Interoperability
- Image Exchange
website: https://www.intelerad.com/
---
