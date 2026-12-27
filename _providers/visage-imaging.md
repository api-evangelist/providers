---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Open API for integrating third-party and customer AI algorithms into the Visage 7 platform and Visage AI Accelerator research server, unifying research and diagnostic imaging. Publicly described as su
  name: Visage 7 AI Open API
  provenance: modeled
  slug: visage-imaging-ai-open-api
- description: REST API introduced in Visage 7 release notes supporting a data-quality (QA) workflow based on delete-and-resend of studies/objects between Visage 7 and connected archives and modalities. Documented o
  name: Visage 7 QA REST API
  provenance: modeled
  slug: visage-imaging-qa-rest-api
- description: Standards-based DICOMweb interface for querying, retrieving, and storing imaging studies against the Visage 7 archive-neutral platform - QIDO-RS (query), WADO-RS / WADO-URI (retrieve), and STOW-RS (st
  name: Visage 7 DICOMweb API
  provenance: modeled
  slug: visage-imaging-dicomweb-api
- description: HL7 v2 messaging and FHIR-based interoperability for order/result and imaging-context exchange between Visage 7, the EHR, and RIS (including FHIR ImagingStudy / DiagnosticReport resources referenced b
  name: Visage 7 HL7 / FHIR Interoperability API
  provenance: modeled
  slug: visage-imaging-hl7-fhir-api
- description: Context / URL launch interface used to open the Visage 7 zero-footprint thin-client viewer to a specific patient, study, or accession from an EHR, RIS, or portal (single sign-on and deep-link paramete
  name: Visage 7 Viewer Launch API
  provenance: modeled
  slug: visage-imaging-viewer-launch-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/visage-imaging/hosts/visage-imaging-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/visage-imaging-hosts.yml
- group: build
  href: https://artifacts.apis.io/visage-imaging/integrations/visage-imaging-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/visage-imaging-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://visageimaging.com/contact/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://visageimaging.com/contact/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://visageimaging.com/privacy-statement/
- group: company
  title: ''
  type: Newsroom
  url: https://visageimaging.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://visageimaging.com/company/team/
- group: company
  title: ''
  type: Blog
  url: https://blog.visageimaging.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.visageimaging.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/visage-imaging/security/visage-imaging-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visage-imaging-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/visage-imaging
- group: company
  title: ''
  type: Website
  url: https://visageimaging.com/
- group: docs
  title: ''
  type: Documentation
  url: https://visageimaging.com/support/product-documentation/
- group: start
  title: ''
  type: ClientPortal
  url: http://www2013.visageimaging.com/support/client-portal/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.promedicus.com/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://blog.visageimaging.com/mcp
  - status: 200
    url: https://visageimaging.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-05'
description: Visage Imaging is a global enterprise imaging vendor and a wholly-owned subsidiary of Pro Medicus Limited (ASX PME). Its flagship Visage 7 Enterprise Imaging Platform delivers server-side rendered images adaptively streamed to an intelligent zero-footprint thin-client viewer for diagnostic radiology, cardiology, and mobile reading, alongside Visage 7 Open Archive and the Visage AI Accelerator research platform. Interoperability is built on healthcare imaging standards - DICOM / DICOMweb, HL7, FHIR, and IHE profiles - and Visage exposes REST and open-API surfaces for AI algorithm integration and QA workflows. There is no public self-service developer portal; API access is partner- and customer-gated (Client Portal login, product documentation login, and an invitation-only AI Accelerator Program), so the API entries below are logically modeled from public product and release-note material rather than a published API reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/visage-imaging.png
layout: provider
modified: '2026-10-06'
name: Visage Imaging
nav: Providers
network: true
overview: 'Visage Imaging is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Enterprise Imaging, Medical Imaging, Radiology, PACS, and DICOM.


  Visage Imaging''s developer surface includes support, engineering blog, documentation, and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 13.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.6
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/visage-imaging/visage-imaging-2026-09-02T170046.png
security:
- kind: domain-security
  name: Visage Imaging Domain Security
  slug: visage-imaging-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: visage-imaging
tags:
- Enterprise Imaging
- Medical Imaging
- Radiology
- PACS
- DICOM
- DICOMweb
- HL7
- FHIR
- Healthcare
- Artificial Intelligence
- Pro Medicus
website: https://visageimaging.com/
---
