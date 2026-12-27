---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Children's Hospital of Philadelphia Agentic Access
  operation_count: 22
  slug: childrens-hospital-of-philadelphia-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- description: MyChart-based patient portal that gives patients, parents and guardians access to virtual medical records, lab results, secure messaging, telehealth visits, medication refills, and appointment schedul
  name: MyCHOP Patient Portal
  slug: mychop-patient-portal
- description: Internet-based portal for referring physician offices that provides real-time, read-only access to the CHOP Epic EMR. Surfaces discharge notes, operative reports, progress notes, consult reports, labs
  name: Link2CHOP Referring Physician Portal
  slug: link2chop-referring-physician-portal
- description: The Center for Data Driven Discovery in Biomedicine (D3b) at CHOP operates the open research data infrastructure for pediatric cancer and rare disease. Programs include RADIANT (Real-time Analysis and
  name: D3b Data Sharing Platforms
  slug: d3b-data-sharing-platforms
- description: CHOP's Department of Biomedical and Health Informatics (DBHi) maintains 168 public repositories covering health data infrastructure, EHR integration, and SMART on FHIR tools. Notable open-source proje
  name: DBHi Biomedical and Health Informatics
  slug: dbhi-biomedical-and-health-informatics
- baseURL: https://epicnsproxy.chop.edu/fhir/api/FHIR/R4
  baseurl_source: declared
  description: HL7 FHIR Bulk Data Access (Flat FHIR) Group-level export.
  name: Children's Hospital of Philadelphia Bulk Data API
  slug: childrens-hospital-of-philadelphia-bulk-data-api
- baseURL: https://epicnsproxy.chop.edu/fhir/api/FHIR/R4
  baseurl_source: declared
  description: Patient-mediated clinical and claims data resources required under CMS-9115-F.
  name: Children's Hospital of Philadelphia Patient Access API
  slug: childrens-hospital-of-philadelphia-patient-access-api
- baseURL: https://epicnsproxy.chop.edu/fhir/api/FHIR/R4
  baseurl_source: declared
  description: Public provider, organization, location, and endpoint resources required under CMS-9115-F.
  name: Children's Hospital of Philadelphia Provider Directory API
  slug: childrens-hospital-of-philadelphia-provider-directory-api
- baseURL: https://epicnsproxy.chop.edu/fhir/api/FHIR/R4
  baseurl_source: declared
  conformant_ops: 0
  description: SMART on FHIR launch and discovery endpoints.
  name: Children's Hospital of Philadelphia SMART API
  slug: childrens-hospital-of-philadelphia-smart-api
artifact_total: 52
collections:
- collection_type: open
  name: Children's Hospital of Philadelphia FHIR R4 Bulk Data API
  slug: open-childrens-hospital-of-philadelphia-bulk-data-api
- collection_type: open
  name: Children's Hospital of Philadelphia FHIR R4 Bulk Data Patient Access API
  slug: open-childrens-hospital-of-philadelphia-patient-access-api
- collection_type: open
  name: Children's Hospital of Philadelphia FHIR R4 Bulk Data Provider Directory API
  slug: open-childrens-hospital-of-philadelphia-provider-directory-api
- collection_type: open
  name: Children's Hospital of Philadelphia FHIR R4 Bulk Data SMART API
  slug: open-childrens-hospital-of-philadelphia-smart-api
- collection_type: open
  name: Children's Hospital of Philadelphia FHIR R4 API
  slug: open-chop-fhir-r4
common:
- group: design
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/rules/chop-fhir-rules.yml
  title: ''
  type: Spectral
  url: rules/chop-fhir-rules.yml
- group: design
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/rules/childrens-hospital-of-philadelphia-rules.yml
  title: ''
  type: Spectral
  url: rules/childrens-hospital-of-philadelphia-rules.yml
- group: design
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/rules/childrens-hospital-of-philadelphia-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/childrens-hospital-of-philadelphia-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/conformance/childrens-hospital-of-philadelphia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/childrens-hospital-of-philadelphia-conformance.yml
- group: other
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/hosts/childrens-hospital-of-philadelphia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/childrens-hospital-of-philadelphia-hosts.yml
- group: build
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/integrations/childrens-hospital-of-philadelphia-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/childrens-hospital-of-philadelphia-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/vendors/childrens-hospital-of-philadelphia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/childrens-hospital-of-philadelphia-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.chop.edu/
- group: other
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/capabilities/childrens-hospital-of-philadelphia-capability-edges.yml
  title: Children's Hospital of Philadelphia Business Capability Map
  type: X-CapabilityMap
  url: capabilities/childrens-hospital-of-philadelphia-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/agentic-access/childrens-hospital-of-philadelphia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/childrens-hospital-of-philadelphia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/security/childrens-hospital-of-philadelphia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/childrens-hospital-of-philadelphia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/authentication/childrens-hospital-of-philadelphia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/childrens-hospital-of-philadelphia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/scopes/childrens-hospital-of-philadelphia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/childrens-hospital-of-philadelphia-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://www.chop.edu
- group: start
  title: Epic on FHIR (Children's Hospital of Philadelphia — Organization ID 332)
  type: DeveloperPortal
  url: https://fhir.epic.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chop-dbhi
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/d3b-center
- group: company
  title: ''
  type: Blog
  url: https://www.chop.edu/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chop.edu/pages/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.chop.edu/contact-us
- group: design
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/rules/chop-fhir-rules.yml
  title: ''
  type: SpectralRules
  url: rules/chop-fhir-rules.yml
- group: design
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/json-ld/childrens-hospital-of-philadelphia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/childrens-hospital-of-philadelphia-context.jsonld
- group: design
  href: https://artifacts.apis.io/childrens-hospital-of-philadelphia/vocabulary/childrens-hospital-of-philadelphia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/childrens-hospital-of-philadelphia-vocabulary.yml
created: '2026-05-23'
description: Founded in 1855 as the first hospital in the United States dedicated to the healthcare of children, Children's Hospital of Philadelphia (CHOP) is a 692-bed flagship pediatric academic medical center affiliated with the University of Pennsylvania Perelman School of Medicine. CHOP records roughly 1.63 million outpatient visits and 34,829 admissions per year and operates one of the largest pediatric research enterprises in the world through its Research Institute and the Center for Data Driven Discovery in Biomedicine (D3b). From an API perspective, CHOP runs a production Epic-backed HL7 FHIR R4 endpoint at `https://epicnsproxy.chop.edu/fhir/api/FHIR/R4` exposing CMS-9115-F Patient Access and Provider Directory resources, US Core 6.1.0, SMART on FHIR, and HL7 Bulk Data. CHOP additionally publishes 320+ public repositories across the `chop-dbhi` (Department of Biomedical and Health Informatics) and `d3b-center` GitHub organizations, plus shared research data platforms including
  RADIANT, CAVATICA, PedcBioPortal, the Children's Brain Tumor Network, and the Kids First Data Resource Center.
examples:
- key_count: 5
  name: Chop Fhir Bulk Export Example
  slug: chop-fhir-bulk-export-example
- key_count: 9
  name: Chop Fhir Observation Example
  slug: chop-fhir-observation-example
- key_count: 10
  name: Chop Fhir Organization Example
  slug: chop-fhir-organization-example
- key_count: 11
  name: Chop Fhir Patient Example
  slug: chop-fhir-patient-example
- key_count: 8
  name: Chop Fhir Practitioner Example
  slug: chop-fhir-practitioner-example
features:
- description: HL7 FHIR R4 server with US Core 6.1.0 conformance and SMART on FHIR authorization, fulfilling CMS-9115-F Patient Access requirements.
  name: CMS-Compliant Patient Access FHIR API
- description: Unauthenticated FHIR resources for Practitioner, PractitionerRole, Organization, Location, and Endpoint.
  name: Public Provider Directory
- description: Group-level $export per the HL7 Bulk Data IG; supports backend services (client_credentials) authentication.
  name: HL7 Bulk Data Access
- description: Capability statement advertises 59 resource types covering clinical, administrative, and financial data, including AllergyIntolerance, Condition, Observation, MedicationRequest, Immunization, Procedure, Encounter, DiagnosticReport, DocumentReference, Coverage, ExplanationOfBenefit, and Claim.
  name: 59 FHIR Resource Types
- description: 168 public DBHi repositories and 153 public D3b repositories spanning ETL, anonymization, biorepository analytics, and SMART apps.
  name: Open-Source Health Informatics Tools
image: https://www.chop.edu/themes/custom/chop/logo.svg
integrations:
- description: CHOP's underlying EHR; the FHIR endpoint is served by Epic November 2025.
  name: Epic EHR
- description: Third-party app developers register apps at fhir.epic.com and target CHOP (Organization ID 332).
  name: Epic on FHIR
- description: SMART on FHIR launch protocols for EHR-integrated and standalone apps.
  name: SMART App Launch
- description: Backend-services authentication and Group-level export.
  name: HL7 FHIR Bulk Data IG
- description: CapabilityStatement instantiates us-core-server profile.
  name: HL7 US Core 6.1.0
- description: Funding partner for the RADIANT pediatric data-sharing platform.
  name: ARPA-H
- description: Funds the Gabriella Miller Kids First Data Resource Center, coordinated by D3b.
  name: NIH Common Fund
- description: Academic affiliate (Perelman School of Medicine).
  name: University of Pennsylvania
json_schemas:
- name: CHOP FHIR Observation
  property_count: 9
  slug: chop-fhir-observation
- name: CHOP FHIR Organization
  property_count: 9
  slug: chop-fhir-organization
- name: CHOP FHIR Patient
  property_count: 10
  slug: chop-fhir-patient
- name: CHOP FHIR Practitioner
  property_count: 7
  slug: chop-fhir-practitioner
jsonld:
- class_count: 22
  name: Childrens Hospital Of Philadelphia Context
  property_count: 0
  slug: childrens-hospital-of-philadelphia-context
layout: provider
modified: '2026-05-23'
name: Children's Hospital of Philadelphia
nav: Providers
network: true
overview: 'Children''s Hospital of Philadelphia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bulk Data API, Patient Access API, Provider Directory API, and 5 more. Tagged areas include Healthcare, Pediatrics, FHIR, SMART on FHIR, and Patient Access.


  The Children''s Hospital of Philadelphia catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Children''s Hospital of Philadelphia''s developer surface includes authentication, developer portal, engineering blog, support, and 19 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Children's Hospital of Philadelphia — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: childrens-hospital-of-philadelphia-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Children's Hospital of Philadelphia API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 3
  slug: childrens-hospital-of-philadelphia-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Children's Hospital of Philadelphia — chop fhir rules
  rule_count: 4
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 2
  slug: chop-fhir-rules
scopes:
- name: Children's Hospital of Philadelphia Scopes
  scope_count: 6
  slug: childrens-hospital-of-philadelphia-scopes
  summary_line: 6 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 12.1
      score: 25.8
      weight: 0.15
    base: 39.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.55
  coverage:
    artifact_dirs: 25
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 8.5
    contract_governance: 31.8
    contract_quality: 69.6
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/childrens-hospital-of-philadelphia/childrens-hospital-of-philadelphia-2026-06-20T174310.png
security:
- kind: authentication
  name: Children's Hospital of Philadelphia Authentication
  slug: childrens-hospital-of-philadelphia-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Children's Hospital of Philadelphia Domain Security
  slug: childrens-hospital-of-philadelphia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: childrens-hospital-of-philadelphia
solutions:
- description: CMS-mandated patient-mediated data access surface.
  name: Patient Access
- description: CMS-mandated public provider directory surface.
  name: Provider Directory
- description: Population-scale data extraction for approved partners.
  name: Bulk Data Analytics
- description: D3b platforms for pediatric cancer and rare-disease research collaboration.
  name: Open Research Data
tags:
- Healthcare
- Pediatrics
- FHIR
- SMART on FHIR
- Patient Access
- Provider Directory
- CMS Interoperability
- US Core
- Bulk Data
- Research Data
- Open Data
use_cases:
- description: Parents and guardians download their child's full clinical and claims history into third-party PHR apps via SMART on FHIR.
  name: Patient-Mediated Data Download
- description: Approved EHR-launched and standalone SMART apps surface CHOP data inside referring-provider and care-coordination tools.
  name: Care-Coordination Apps
- description: Approved system-level clients run Group-level $export to extract de-identified cohorts for research and quality measurement.
  name: Population Analytics
- description: D3b platforms (RADIANT, CAVATICA, PedcBioPortal, CBTN) enable multi-site sharing of pediatric oncology and rare-disease data.
  name: Pediatric Cancer Research Collaboration
- description: Link2CHOP gives credentialed referring physicians live access to discharge notes, labs, imaging, medications, and diagnoses for shared patients.
  name: Referring Provider Read-Only EMR Access
website: https://www.chop.edu/
---
