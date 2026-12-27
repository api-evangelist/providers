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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Administrative Office of the U.S. Courts Agentic Access
  operation_count: 4
  slug: administrative-office-of-the-u-s-courts-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 2
apis:
- baseURL: https://qa-pcl.uscourts.gov/pcl-public-api/rest
  baseurl_source: spec
  description: The Cases API from Administrative Office of the U.S. Courts — 1 operation(s) for cases.
  name: Administrative Office of the U.S. Courts Cases API
  slug: administrative-office-of-the-u-s-courts-cases-api
- baseURL: https://qa-pcl.uscourts.gov/pcl-public-api/rest
  baseurl_source: spec
  description: The Parties API from Administrative Office of the U.S. Courts — 1 operation(s) for parties.
  name: Administrative Office of the U.S. Courts Parties API
  slug: administrative-office-of-the-u-s-courts-parties-api
- baseURL_template: https://{environment}.uscourts.gov
  baseurl_source: spec_template
  description: The Services API from Administrative Office of the U.S. Courts — 2 operation(s) for services.
  name: Administrative Office of the U.S. Courts Services API
  slug: administrative-office-of-the-u-s-courts-services-api
artifact_total: 28
collections:
- collection_type: open
  name: Administrative Office of the U.S. Courts PACER Authentication Cases API
  slug: open-administrative-office-of-the-u-s-courts-cases-api
- collection_type: open
  name: Administrative Office of the U.S. Courts PACER Authentication Cases Parties API
  slug: open-administrative-office-of-the-u-s-courts-parties-api
- collection_type: open
  name: Administrative Office of the U.S. Courts PACER Authentication Cases Services API
  slug: open-administrative-office-of-the-u-s-courts-services-api
- collection_type: open
  name: Administrative Office of the U.S. Courts PACER Authentication API
  slug: open-pacer-authentication-api
- collection_type: open
  name: Administrative Office of the U.S. Courts PACER Case Locator API
  slug: open-pacer-case-locator-pcl-api
common:
- group: commercial
  href: https://artifacts.apis.io/administrative-office-of-the-u-s-courts/plans/administrative-office-of-the-u-s-courts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/administrative-office-of-the-u-s-courts-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/administrative-office-of-the-u-s-courts/rate-limits/administrative-office-of-the-u-s-courts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/administrative-office-of-the-u-s-courts-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/administrative-office-of-the-u-s-courts/finops/administrative-office-of-the-u-s-courts-finops.yml
  title: ''
  type: FinOps
  url: finops/administrative-office-of-the-u-s-courts-finops.yml
- group: other
  href: https://artifacts.apis.io/administrative-office-of-the-u-s-courts/capabilities/administrative-office-of-the-u-s-courts-capability-edges.yml
  title: Administrative Office of the U.S. Courts Business Capability Map
  type: CapabilityMap
  url: capabilities/administrative-office-of-the-u-s-courts-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/administrative-office-of-the-u-s-courts/agentic-access/administrative-office-of-the-u-s-courts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/administrative-office-of-the-u-s-courts-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/administrative-office-of-the-u-s-courts/security/administrative-office-of-the-u-s-courts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/administrative-office-of-the-u-s-courts-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.uscourts.gov/feed
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/administrative-office-of-the-united-states-courts
- group: company
  title: ''
  type: Website
  url: https://www.uscourts.gov/
- group: start
  title: ''
  type: Portal
  url: https://pacer.uscourts.gov/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pacer.uscourts.gov/file-case/developer-resources
- group: start
  title: ''
  type: Signup
  url: https://pacer.uscourts.gov/register-account
- group: operate
  title: ''
  type: Contact
  url: https://pacer.uscourts.gov/contact-us
created: '2024-11-20'
description: The Administrative Office of the United States Courts is the administrative agency of the United States federal court system, established in 1939. It provides legislative, administrative, legal, financial, management, program, and information technology support services to the federal courts. The agency operates PACER (Public Access to Court Electronic Records), which provides programmatic access to case and docket information from Federal Appellate, District, and Bankruptcy courts via the PACER Authentication API and PACER Case Locator (PCL) REST API. The agency also provides CM/ECF developer resources for building tools that interface with the Case Management and Electronic Case Filing system.
features:
- description: Programmatic search across a nationwide index of all Federal Appellate, District, and Bankruptcy court cases using the PCL REST API, supporting case search and party search with immediate and batch result modes.
  name: Federal Court Case Search
- description: Token-based authentication API enabling automated systems to obtain PACER authentication tokens without requiring a user interface, suitable for integration into automated data pipelines and legal research tools.
  name: Automated PACER Authentication
- description: Technical resources for developers building tools that interface with the Case Management and Electronic Case Filing (CM/ECF) system, including XML tag specifications, NextGen CM/ECF documentation, and release notes for appellate and bankruptcy systems.
  name: CM/ECF Developer Integration
- description: JSON and XML data feeds providing court lookup information for identifying CM/ECF courts and their configurations, available for integration into court filing software.
  name: Court Lookup Data Feeds
- description: Specialized resources for bankruptcy petition preparation software and case trustee management software vendors, including creditor claim filing specifications and official form changes.
  name: Bankruptcy Filing Integration
- description: Commercial users can run large batch data pulls via the PCL API, with recommended off-peak hours (6 p.m. to 6 a.m. Central Time) to minimize system impact.
  name: Bulk Data Access
finops:
- has_sources: false
  method: generated
  name: Administrative Office of the U.S. Courts Finops
  primary_unit: request
  service_category: API
  slug: administrative-office-of-the-u-s-courts-finops
  template: true
image: /assets/icons/administrative-office-of-the-u-s-courts.png
integrations:
- description: Case Management and Electronic Case Filing system for all federal courts.
  name: CM/ECF System
- description: Nationwide index of federal court cases searchable via REST API.
  name: PACER Case Locator
- description: Next-generation electronic filing system with enhanced developer integration support.
  name: NextGen CM/ECF
layout: provider
modified: '2026-05-19'
name: Administrative Office of the U.S. Courts
nav: Providers
network: true
overview: 'Administrative Office of the U.S. Courts publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Cases API, Parties API, and Services API. Tagged areas include Courts, Federal Government, Legal, PACER, and Case Records.


  The Administrative Office of the U.S. Courts catalog on APIs.io includes 1 Spectral governance ruleset.


  Administrative Office of the U.S. Courts'' developer surface includes engineering blog, developer portal, signup flow, and 10 more developer resources.'
plans:
- name: Administrative Office of the U.S. Courts Plans Pricing
  plan_count: 3
  slug: administrative-office-of-the-u-s-courts-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Administrative Office of the U.S. Courts Rate Limits
  slug: administrative-office-of-the-u-s-courts-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Administrative Office of the U.S. Courts API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: administrative-office-of-the-u-s-courts-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.19
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/administrative-office-of-the-u-s-courts/administrative-office-of-the-u-s-courts-2026-06-20T164757.png
security:
- kind: domain-security
  name: Administrative Office of the U.S. Courts Domain Security
  slug: administrative-office-of-the-u-s-courts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: administrative-office-of-the-u-s-courts
tags:
- Courts
- Federal Government
- Legal
- PACER
- Case Records
- Judiciary
- Open Data
use_cases:
- description: Law firms and legal research platforms can use the PCL API to programmatically search federal court case indexes and retrieve case and party information for automated legal research workflows.
  name: Legal Research Automation
- description: Corporate legal departments can monitor federal court filings involving specific parties, cases, or subject matters using automated PCL API queries.
  name: Litigation Monitoring
- description: Bankruptcy petition preparation software and trustee management applications can integrate with CM/ECF and PACER APIs to file documents, retrieve case data, and manage creditor information.
  name: Bankruptcy Software Integration
- description: Academic researchers and legal analytics firms can build datasets of federal court case activity using batch PCL API searches across federal court jurisdictions.
  name: Court Data Analytics
- description: Legal technology companies can build PACER-integrated products for case tracking, docket monitoring, and court record retrieval using the PACER Authentication and PCL APIs.
  name: Legal Technology Development
website: https://www.uscourts.gov/
---
