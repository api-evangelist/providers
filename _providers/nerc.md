---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.nerc.com/
- group: start
  title: ERO Portal - account registration and access requests for NERC data stores and applications. Not a developer portal.
  type: Portal
  url: https://eroportal.nerc.net/
- group: docs
  title: Reliability Standards (web and PDF only, no machine-readable contract)
  type: Documentation
  url: https://www.nerc.com/standards/reliability-standards
- group: docs
  title: Compliance Registry Files - the public register of registered entities
  type: Documentation
  url: https://www.nerc.com/programs/registration/compliance-registry-files
- group: other
  title: NERC Compliance Registry Matrix (XLSX, anonymous download, no API)
  type: DataCatalog
  url: https://www.nerc.com/globalassets/programs/registration/compliance-registry-files/nerc_compliance_registry_matrix_excel.xlsx
- group: docs
  title: Generating Availability Data System (GADS) - mandatory submission, confidential data, aggregated statistics published as PDF only
  type: Documentation
  url: https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system
- group: docs
  title: Transmission Availability Data System (TADS) - Power BI dashboards, no data API
  type: Documentation
  url: https://www.nerc.com/programs/reliability-assessment--performance-analysis/transmission-availability-data-system
- group: docs
  title: Align and Secure Evidence Locker (CMEP compliance platform, gated)
  type: Documentation
  url: https://www.nerc.com/applications/align-and-secure-evidence-locker-sel
- group: docs
  title: Centralized Organization Registration ERO System (CORES), gated
  type: Documentation
  url: https://www.nerc.com/applications/centralized-organization-registration-ero-system-cores-technology-project
- group: docs
  title: NERC Data Stores and Extranet Sites (ERO Portal account required)
  type: Documentation
  url: https://www.nerc.com/applications/nerc-data-stores--extranet-sites
- group: operate
  title: ''
  type: Support
  url: https://support.nerc.net/
- group: company
  title: ''
  type: Blog
  url: https://www.nerc.com/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nerc.com/legal-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nerc.com/terms-of-use-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/north-american-electric-reliability-corporation/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/NERC_Official
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@NERCOfficial
- group: company
  title: Electricity Information Sharing and Analysis Center (E-ISAC) - membership-gated Salesforce Experience Cloud portal
  type: Website
  url: https://www.eisac.com/
- group: company
  title: NERC Alerts system
  type: Website
  url: https://www.nercalerts.com/index.php
- group: operate
  title: Reliability Standards Under Development - the forward work plan for NERC's standards, backed by the multi-year Reliability Standards Development Plan (2026-2028 edition posted August 2025). A standards roadmap, not an API roadmap.
  type: Roadmap
  url: https://www.nerc.com/standards/reliability-standards-under-development
- group: agent
  href: https://artifacts.apis.io/nerc/well-known/nerc-well-known.yml
  title: Discovery-surface index across every NERC-operated host. Only real hit is the E-ISAC OpenID Connect discovery document; www.nerc.com serves no /.well-known document at all.
  type: WellKnown
  url: well-known/nerc-well-known.yml
- group: other
  href: https://artifacts.apis.io/nerc/well-known/nerc-eisac-openid-configuration.json
  title: E-ISAC OpenID Connect discovery document (https://www.eisac.com/.well-known/openid-configuration), captured verbatim. Salesforce Experience Cloud issuer metadata; protected resources are membership-gated.
  type: OpenIDConnect
  url: well-known/nerc-eisac-openid-configuration.json
- group: other
  href: https://artifacts.apis.io/nerc/well-known/nerc-robots.txt
  title: 'Cloudflare-managed Content Signals declaration captured verbatim: search=yes, ai-train=no, use=reference, with explicit Disallow blocks for GPTBot, ClaudeBot, Google-Extended, CCBot, Amazonbot, Applebot-Extended, Bytespider and meta-externalagent.'
  type: ContentSignal
  url: well-known/nerc-robots.txt
- group: auth
  href: https://artifacts.apis.io/nerc/authentication/nerc-authentication.yml
  title: Probed authentication profile. No API keys, no developer credentials, no machine-to-machine grant anywhere; interactive login only, plus the E-ISAC OAuth2/OIDC issuer.
  type: Authentication
  url: authentication/nerc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nerc/scopes/nerc-scopes.yml
  title: The 36 OAuth scopes advertised by the E-ISAC issuer (Salesforce platform scope set). NERC publishes no scope reference of its own.
  type: OAuthScopes
  url: scopes/nerc-scopes.yml
- group: design
  href: https://artifacts.apis.io/nerc/conformance/nerc-conformance.yml
  title: Standards conformance with evidence - OIDC discovery and Content Signals conform; OpenAPI, AsyncAPI, GraphQL, security.txt, RFC 9457, data.json, apis.json and llms.txt do not exist.
  type: Conformance
  url: conformance/nerc-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nerc/security/nerc-domain-security.yml
  title: TLS/HSTS/DNSSEC/CAA/SPF/DMARC probe results for nerc.com, nerc.net and eisac.com.
  type: DomainSecurity
  url: security/nerc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nerc/llms/nerc-llms.txt
  title: Generated llms.txt - NERC publishes none (/llms.txt returns HTTP 404).
  type: LLMsTxt
  url: llms/nerc-llms.txt
created: '2026-07-27'
description: 'The North American Electric Reliability Corporation (NERC) is the not-for-profit international regulatory authority certified by FERC in July 2006 as the Electric Reliability Organization under Section 215 of the Federal Power Act, added by the Energy Policy Act of 2005. From offices in Washington, DC and Atlanta, and working through six Regional Entities (MRO, NPCC, RF, SERC, Texas RE, WECC), NERC develops and enforces the mandatory Reliability Standards, including the CIP cyber security standards, that govern the bulk power system across the contiguous United States, all of Canada, and a portion of Baja California, Mexico. It registers and certifies the entities that operate that system, monitors and enforces compliance, runs the Electricity Information Sharing and Analysis Center (E-ISAC), and collects mandatory industry performance data through Rules of Procedure Section 1600 data requests into GADS, TADS, DADS and MIDAS. NERC sits at the top of the North American bulk-power
  value chain, above the ISOs/RTOs, transmission owners and generator owners it registers, and entirely above the retail utility-to-customer relationship. Its API posture is the plainest in this series. NERC publishes NO developer API, NO OpenAPI, NO SDK, NO developer portal and NO open data portal. A site search of nerc.com for the term API on 2026-07-27 returned zero matching documents. NERC is a MANDATOR of energy data, not a publisher of it. The obligation it imposes is to SUBMIT data upward to NERC, and the data submitted is explicitly confidential under Rules of Procedure Section 1500. What NERC does publish anonymously is documents: reliability assessments, the State of Reliability report, aggregated GADS/TADS statistics, Power BI dashboards and the public NERC Compliance Registry Matrix spreadsheet of every registered entity. Everything machine-facing, including the ERO Portal, Align, the Secure Evidence Locker, CORES, the GADS/TADS data stores and the E-ISAC portal, is behind an
  approved account. No Green Button, no ESPI, no consumer data right, and no consumer usage or billing API exists anywhere in NERC''s surface, because retail customer data is outside its reach entirely. NERC is a regulator whose peer FERC publishes a documented public API and whose neighbour EIA publishes one of the best government APIs anywhere, while NERC itself publishes none.'
image: https://www.nerc.com/globalassets/nerc-logo.png
layout: provider
modified: '2026-07-27'
name: NERC
nav: Providers
network: true
overview: 'NERC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United States, Canada, Electricity, and Grid.


  NERC''s developer surface includes developer portal, documentation, support, engineering blog, YouTube channel, authentication, and 22 more developer resources.'
random_paper: 24
scopes:
- name: NERC Scopes
  scope_count: 36
  slug: nerc-scopes
  summary_line: 36 scopes · authorizationCode/implicit
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 13.2
      score: 25.5
      weight: 0.15
    base: 16.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.2
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nerc/nerc-2026-08-07T184904.png
security:
- kind: authentication
  name: NERC Authentication
  slug: nerc-authentication
  summary_line: none/oauth2/openIdConnect · 0 schemes
- kind: domain-security
  name: NERC Domain Security
  slug: nerc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nerc
tags:
- Energy
- United States
- Canada
- Electricity
- Grid
- Regulator
- Government
- Reliability
- Bulk Power System
- Critical Infrastructure
- Cybersecurity
- Energy Markets
- Compliance
website: https://www.nerc.com/
---
