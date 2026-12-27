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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cybersecurity and Infrastructure Security Agency Agentic Access
  operation_count: 3
  slug: cybersecurity-and-infrastructure-security-agency-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: CISA's Automated Indicator Sharing (AIS) program uses a TAXII 2.1 server to deliver STIX-formatted cyber threat indicators (CTI) and defensive measures (DM) to vetted partners. AIS includes AIS PUBLIC
  name: CISA Automated Indicator Sharing (AIS) TAXII Server
  slug: ais
- description: 'CISA publishes Cybersecurity Advisories (CSAs), Industrial Control Systems Advisories (ICSAs), and Common Security Advisory Framework (CSAF) JSON documents describing tactics, techniques, indicators, '
  name: CISA Cybersecurity Advisories
  slug: advisories
- baseURL: https://raw.githubusercontent.com/cisagov/kev-data/develop
  baseurl_source: declared
  conformant_ops: 1
  description: Known Exploited Vulnerabilities catalog feed
  name: Cybersecurity and Infrastructure Security Agency KEV API
  slug: cybersecurity-and-infrastructure-security-agency-kev-api
- baseURL: https://raw.githubusercontent.com/cisagov/kev-data/develop
  baseurl_source: declared
  conformant_ops: 0
  description: JSON Schema for the KEV catalog
  name: Cybersecurity and Infrastructure Security Agency Schema API
  slug: cybersecurity-and-infrastructure-security-agency-schema-api
artifact_total: 19
collections:
- collection_type: open
  name: CISA Known Exploited Vulnerabilities (KEV) Catalog API
  slug: open-cisa-kev
- collection_type: open
  name: CISA Known Exploited Vulnerabilities () Catalog KEV API
  slug: open-cybersecurity-and-infrastructure-security-agency-kev-api
- collection_type: open
  name: CISA Known Exploited Vulnerabilities () Catalog KEV Schema API
  slug: open-cybersecurity-and-infrastructure-security-agency-schema-api
common:
- group: design
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/rules/cybersecurity-and-infrastructure-security-agency-rules.yml
  title: ''
  type: Spectral
  url: rules/cybersecurity-and-infrastructure-security-agency-rules.yml
- group: design
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/rules/cybersecurity-and-infrastructure-security-agency-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cybersecurity-and-infrastructure-security-agency-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/rules/cisa-kev-rules.yml
  title: ''
  type: Spectral
  url: rules/cisa-kev-rules.yml
- group: design
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/json-ld/cybersecurity-and-infrastructure-security-agency-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cybersecurity-and-infrastructure-security-agency-context.jsonld
- group: design
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/vocabulary/cybersecurity-and-infrastructure-security-agency-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cybersecurity-and-infrastructure-security-agency-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/data-model/cybersecurity-and-infrastructure-security-agency-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cybersecurity-and-infrastructure-security-agency-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/security/cybersecurity-and-infrastructure-security-agency-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cybersecurity-and-infrastructure-security-agency-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/conformance/cybersecurity-and-infrastructure-security-agency-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cybersecurity-and-infrastructure-security-agency-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/well-known/cybersecurity-and-infrastructure-security-agency-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cybersecurity-and-infrastructure-security-agency-security.txt
- group: agent
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/well-known/cybersecurity-and-infrastructure-security-agency-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cybersecurity-and-infrastructure-security-agency-well-known.yml
- group: other
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/hosts/cybersecurity-and-infrastructure-security-agency-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cybersecurity-and-infrastructure-security-agency-hosts.yml
- group: other
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/vendors/cybersecurity-and-infrastructure-security-agency-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cybersecurity-and-infrastructure-security-agency-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.cisa.gov/news-events/news
- group: other
  title: ''
  type: Leadership
  url: https://www.cisa.gov/about/leadership
- group: commercial
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/plans/cybersecurity-and-infrastructure-security-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cybersecurity-and-infrastructure-security-agency-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/rate-limits/cybersecurity-and-infrastructure-security-agency-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cybersecurity-and-infrastructure-security-agency-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/finops/cybersecurity-and-infrastructure-security-agency-finops.yml
  title: ''
  type: FinOps
  url: finops/cybersecurity-and-infrastructure-security-agency-finops.yml
- group: other
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/capabilities/cybersecurity-and-infrastructure-security-agency-capability-edges.yml
  title: Cybersecurity and Infrastructure Security Agency Business Capability Map
  type: CapabilityMap
  url: capabilities/cybersecurity-and-infrastructure-security-agency-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/agentic-access/cybersecurity-and-infrastructure-security-agency-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cybersecurity-and-infrastructure-security-agency-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/security/cybersecurity-and-infrastructure-security-agency-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cybersecurity-and-infrastructure-security-agency-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/security/cybersecurity-and-infrastructure-security-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cybersecurity-and-infrastructure-security-agency-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cisagov
- group: company
  title: ''
  type: Website
  url: https://www.cisa.gov
- group: other
  title: ''
  type: KEVCatalog
  url: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- group: other
  title: ''
  type: Advisories
  url: https://www.cisa.gov/news-events/cybersecurity-advisories
- group: other
  title: ''
  type: Topics
  url: https://www.cisa.gov/topics
- group: build
  title: ''
  type: ResourcesAndTools
  url: https://www.cisa.gov/resources-tools
- group: company
  title: ''
  type: NewsAndEvents
  url: https://www.cisa.gov/news-events
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cisagov
- group: other
  title: ''
  type: KEVDataMirror
  url: https://github.com/cisagov/kev-data
- group: operate
  title: ''
  type: ContactUs
  url: https://www.cisa.gov/about/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisa.gov/privacy-policy
- group: design
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/json-ld/cisa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisa-context.jsonld
- group: docs
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/json-schema/cisa-kev-vulnerability-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cisa-kev-vulnerability-schema.json
- group: design
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/vocabulary/cisa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisa-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/rules/cisa-kev-rules.yml
  title: ''
  type: Rules
  url: rules/cisa-kev-rules.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cisa.gov/cybersecurity-advisories/all.xml
- group: other
  href: https://artifacts.apis.io/cybersecurity-and-infrastructure-security-agency/privacy/cybersecurity-and-infrastructure-security-agency-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cybersecurity-and-infrastructure-security-agency-privacy-policy.yml
- group: company
  title: ''
  type: Website
  url: https://www.cisa.gov
coverage:
  checked: '2026-12-08'
  detail: All attempted spec URLs returned 404 or redirects and the GraphQL endpoint is opaque (403), so no machine‑readable API description is available.
  evidence:
  - status: 404
    url: https://www.cisa.gov/openapi.json
  - status: 302
    url: https://myservices.cisa.gov/openapi.yaml
  - status: 403
    url: https://www.cisa.gov/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-12-03'
description: The Cybersecurity and Infrastructure Security Agency (CISA) is the United States federal civilian cybersecurity agency, part of the Department of Homeland Security. CISA reduces cybersecurity and physical security risk for the nation, coordinates federal civilian cyber defense, and partners with state, local, tribal, and territorial governments and the private sector. CISA publishes a number of public, unauthenticated machine-readable feeds, including the Known Exploited Vulnerabilities (KEV) catalog (mandatorily remediated by federal civilian agencies under Binding Operational Directive 22-01), Cybersecurity Advisories, and Common Security Advisory Framework (CSAF) advisories. CISA also operates an Automated Indicator Sharing (AIS) TAXII 2.1 server that delivers STIX cyber threat indicators to vetted partners under a Terms of Use and Interconnection Agreement.
finops:
- has_sources: false
  method: generated
  name: Cybersecurity and Infrastructure Security Agency Finops
  primary_unit: request
  service_category: API
  slug: cybersecurity-and-infrastructure-security-agency-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cybersecurity-and-infrastructure-security-agency.png
json_schemas:
- name: KevVulnerability
  property_count: 11
  slug: cisa-kev-vulnerability
jsonld:
- class_count: 18
  name: Cisa Context
  property_count: 0
  slug: cisa-context
- class_count: 2
  name: Cybersecurity And Infrastructure Security Agency Context
  property_count: 16
  slug: cybersecurity-and-infrastructure-security-agency-context
layout: provider
modified: '2026-05-19'
name: Cybersecurity and Infrastructure Security Agency
nav: Providers
network: true
overview: 'Cybersecurity and Infrastructure Security Agency publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including KEV API, Schema API, and 2 more. Tagged areas include Advisories, AIS, Binding Operational Directive, CSAF, and CVE.


  The Cybersecurity and Infrastructure Security Agency catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Cybersecurity and Infrastructure Security Agency''s developer surface includes engineering blog and 38 more developer resources.'
plans:
- name: Cybersecurity and Infrastructure Security Agency Plans Pricing
  plan_count: 3
  slug: cybersecurity-and-infrastructure-security-agency-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Cybersecurity and Infrastructure Security Agency Rate Limits
  slug: cybersecurity-and-infrastructure-security-agency-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Cybersecurity and Infrastructure Security Agency — cisa kev rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: cisa-kev-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cybersecurity and Infrastructure Security Agency — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cybersecurity-and-infrastructure-security-agency-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Cybersecurity and Infrastructure Security Agency API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: cybersecurity-and-infrastructure-security-agency-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 13.3
      score: 23.9
      weight: 0.15
    base: 34.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.49
  coverage:
    artifact_dirs: 27
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 31.8
    contract_quality: 60.1
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cybersecurity-and-infrastructure-security-agency/cybersecurity-and-infrastructure-security-agency-2026-06-20T175408.png
security:
- kind: domain-security
  name: Cybersecurity and Infrastructure Security Agency Domain Security
  slug: cybersecurity-and-infrastructure-security-agency-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cybersecurity and Infrastructure Security Agency Vulnerability Disclosure
  slug: cybersecurity-and-infrastructure-security-agency-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cybersecurity-and-infrastructure-security-agency
tags:
- Advisories
- AIS
- Binding Operational Directive
- CSAF
- CVE
- CWE
- Cybersecurity
- Federal Government
- Government
- ICS-CERT
- Information Sharing
- KEV
- Known Exploited Vulnerabilities
- Risk Management
- Security
- STIX
- TAXII
- Threat Intelligence
- Vulnerability Management
website: https://www.cisa.gov
---
