---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Public Access to Court Electronic Records (PACER) provides online access to U.S. Federal Court case and docket information from Federal Courts including the U.S. Court of Appeals for the Federal Circu
  name: PACER - Public Access to Court Electronic Records
  slug: pacer
- description: 'Public access to U.S. Court of Appeals for the Federal Circuit opinions, orders, and judgments. Includes precedential opinions, Rule 36 judgments, non-ministerial orders, and errata. Available online '
  name: Federal Circuit Opinions and Orders
  slug: opinions-orders
- description: Case information and records for the U.S. Court of Appeals for the Federal Circuit. Cases filed on or after March 1, 2012, are available through PACER or at public terminals in the Clerk's Office. The
  name: Federal Circuit Case Records
  slug: case-records
artifact_total: 32
common:
- group: commercial
  href: https://artifacts.apis.io/us-court-of-appeals-for-the-federal-circuit/plans/us-court-of-appeals-for-the-federal-circuit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-court-of-appeals-for-the-federal-circuit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-court-of-appeals-for-the-federal-circuit/rate-limits/us-court-of-appeals-for-the-federal-circuit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-court-of-appeals-for-the-federal-circuit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-court-of-appeals-for-the-federal-circuit/finops/us-court-of-appeals-for-the-federal-circuit-finops.yml
  title: ''
  type: FinOps
  url: finops/us-court-of-appeals-for-the-federal-circuit-finops.yml
- group: auth
  href: https://artifacts.apis.io/us-court-of-appeals-for-the-federal-circuit/security/us-court-of-appeals-for-the-federal-circuit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-court-of-appeals-for-the-federal-circuit-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cafc.uscourts.gov/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/court-of-appeals-for-the-federal-circuit
- group: company
  title: ''
  type: Website
  url: https://www.cafc.uscourts.gov/
- group: docs
  title: Case Information
  type: Documentation
  url: https://www.cafc.uscourts.gov/home/case-information/
- group: docs
  title: Opinions and Orders
  type: Documentation
  url: https://www.cafc.uscourts.gov/home/case-information/opinions-orders/
- group: start
  title: PACER Registration
  type: GettingStarted
  url: https://pacer.uscourts.gov/
- group: docs
  title: PACER Developer Resources
  type: APIReference
  url: https://pacer.uscourts.gov/file-case/developer-resources
- group: docs
  title: Rules and Procedures
  type: Documentation
  url: https://www.cafc.uscourts.gov/home/rules-procedures/
- group: operate
  title: Contact the Court
  type: Contact
  url: https://www.cafc.uscourts.gov/home/about-the-court/contact/
- group: design
  title: US Court of Appeals for the Federal Circuit Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/us-court-of-appeals-for-the-federal-circuit/refs/heads/main/vocabulary/us-court-of-appeals-for-the-federal-circuit-vocabulary.yml
- group: design
  title: US Court of Appeals for the Federal Circuit JSON-LD Context
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/us-court-of-appeals-for-the-federal-circuit/refs/heads/main/json-ld/us-court-of-appeals-for-the-federal-circuit-context.jsonld
created: '2024-12-25'
description: The US Court of Appeals for the Federal Circuit is a federal appellate court with nationwide jurisdiction over cases involving patent law, international trade, government contracts, federal employment, veterans' benefits, and other specialized areas of federal law. The court provides public access to opinions and orders online from 2004 to present, with full case records accessible via PACER for cases filed after March 1, 2012. The PACER system offers developer APIs including the Authentication API and the Case Locator (PCL) API for programmatic access to federal case data across all federal courts.
examples:
- key_count: 11
  name: Cafc Case Example
  slug: cafc-case-example
- key_count: 9
  name: Cafc Docket Entry Example
  slug: cafc-docket-entry-example
- key_count: 10
  name: Cafc Opinion Example
  slug: cafc-opinion-example
features:
- description: Programmatic access to the nationwide federal court case index via the PACER Case Locator (PCL) API, enabling searches for cases and associated parties across all federal courts including the Federal Circuit.
  name: PACER Case Locator API
- description: API allowing automated authentication to PACER without a user interface, enabling programmatic access to court records using PACER credentials.
  name: PACER Authentication API
- description: Court's electronic filing system (CM/ECF) for filing and managing case documents. Provides XML tags and NextGen CM/ECF integration.
  name: CM/ECF Electronic Filing
- description: Free public access to all Federal Circuit opinions, orders, and judgments published from October 2004 to present in PDF format.
  name: Online Opinions and Orders
- description: Online calendar of scheduled oral argument cases and courtroom assignments at the Federal Circuit.
  name: Scheduled Cases Calendar
- description: Aggregated case statistics and reports available through the court's media and public information pages, plus data request process.
  name: Statistical Reports
finops:
- has_sources: false
  method: generated
  name: US Court of Appeals for the Federal Circuit Finops
  primary_unit: request
  service_category: API
  slug: us-court-of-appeals-for-the-federal-circuit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-court-of-appeals-for-the-federal-circuit.png
integrations:
- description: Federal Circuit case records fully integrated with the nationwide PACER federal court records system and CM/ECF filing system.
  name: PACER System
- description: Free Law Project's CourtListener provides API access to Federal Circuit opinions and RECAP-archived PACER documents.
  name: CourtListener
- description: Justia aggregates Federal Circuit case docket information and provides public access to filings.
  name: Justia Dockets
json_schemas:
- name: FederalCircuitCase
  property_count: 11
  slug: cafc-case
- name: DocketEntry
  property_count: 9
  slug: cafc-docket-entry
- name: FederalCircuitOpinion
  property_count: 10
  slug: cafc-opinion
json_structures:
- name: Cafc Case Structure
  property_count: 11
  slug: cafc-case-structure
- name: Cafc Docket Entry Structure
  property_count: 9
  slug: cafc-docket-entry-structure
- name: Cafc Opinion Structure
  property_count: 10
  slug: cafc-opinion-structure
jsonld:
- class_count: 5
  name: Us Court Of Appeals For The Federal Circuit Context
  property_count: 25
  slug: us-court-of-appeals-for-the-federal-circuit-context
layout: provider
modified: '2026-05-03'
name: US Court of Appeals for the Federal Circuit
nav: Providers
network: true
overview: 'US Court of Appeals for the Federal Circuit is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Legal, Patent Law, Federal Courts, and Appellate Courts.


  The US Court of Appeals for the Federal Circuit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  US Court of Appeals for the Federal Circuit''s developer surface includes engineering blog, documentation, getting-started guide, API reference, and 11 more developer resources.'
plans:
- name: US Court of Appeals for the Federal Circuit Plans Pricing
  plan_count: 3
  slug: us-court-of-appeals-for-the-federal-circuit-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: US Court of Appeals for the Federal Circuit Rate Limits
  slug: us-court-of-appeals-for-the-federal-circuit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US Court of Appeals for the Federal Circuit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: us-court-of-appeals-for-the-federal-circuit-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.3
      score: 5.7
      weight: 0.15
    base: 25.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.1
  coverage:
    artifact_dirs: 14
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 31.7
    developer_ergonomics: 30.2
    discoverability: 62.5
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/us-court-of-appeals-for-the-federal-circuit/us-court-of-appeals-for-the-federal-circuit-2026-06-20T200611.png
security:
- kind: domain-security
  name: US Court of Appeals for the Federal Circuit Domain Security
  slug: us-court-of-appeals-for-the-federal-circuit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: us-court-of-appeals-for-the-federal-circuit
tags:
- Federal Government
- Legal
- Patent Law
- Federal Courts
- Appellate Courts
use_cases:
- description: Researching Federal Circuit patent law precedent using published opinions, orders, and PACER case dockets.
  name: Patent Case Legal Research
- description: Finding Federal Circuit decisions on government contracts, federal employment, veterans benefits, and specialized federal jurisdiction.
  name: Federal Employment and Veterans Claims Research
- description: Programmatic access to Federal Circuit case dockets, filings, and documents using the PACER Authentication API and Case Locator API.
  name: Court Records Access via PACER
- description: Monitoring active Federal Circuit cases, oral arguments, and new opinions relevant to specific technology, trade, or legal areas.
  name: Appellate Monitoring
- description: Using PACER data to analyze trends in Federal Circuit patent, trade, and government contract decisions for legal research.
  name: Legal Data Analytics
website: https://www.cafc.uscourts.gov/
---
