---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PubChem Agentic Access
  operation_count: 12
  slug: pubchem-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- description: The PUG View API provides access to the full structured compound and substance pages as seen on the PubChem website, organized as hierarchical sections covering names, structures, physical and chemica
  name: PubChem PUG View API
  slug: pubchem-pug-view-api
- description: Legacy SOAP/XML web service interface for PubChem providing structure search, identity search, and chemical standardization capabilities. Supports submitting queries and retrieving results in ASN.1, X
  name: PubChem PUG SOAP API
  slug: pubchem-pug-soap-api
- description: Generates 2D and 3D structure images for chemical compounds by CID, SID, SMILES, or InChI. Returns PNG images at configurable sizes, suitable for embedding in applications and documents.
  name: PubChem Structure Image Service
  slug: pubchem-structure-image-service
- description: Bulk identifier conversion service for translating between PubChem CIDs, SIDs, and external identifiers such as CAS Registry Numbers, ChEMBL IDs, ChEBI IDs, and other registry identifiers at scale.
  name: PubChem Identifier Exchange Service
  slug: pubchem-identifier-exchange-service
- baseURL: https://pubchem.ncbi.nlm.nih.gov/rest/pug
  baseurl_source: declared
  description: Operations on compound records
  name: PubChem Compounds API
  slug: pubchem-compounds-api
- baseURL: https://pubchem.ncbi.nlm.nih.gov/rest/pug
  baseurl_source: declared
  description: Chemical structure search operations
  name: PubChem Structure Search API
  slug: pubchem-structure-search-api
- baseURL: https://pubchem.ncbi.nlm.nih.gov/rest/pug
  baseurl_source: declared
  description: Utility operations
  name: PubChem Utilities API
  slug: pubchem-utilities-api
artifact_total: 22
collections:
- collection_type: open
  name: PubChem PUG REST Compounds API
  slug: open-pubchem-compounds-api
- collection_type: open
  name: PubChem PUG REST Compounds Structure Search API
  slug: open-pubchem-structure-search-api
- collection_type: open
  name: PubChem PUG REST Compounds Utilities API
  slug: open-pubchem-utilities-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.nih.gov/
- group: agent
  href: https://artifacts.apis.io/pubchem/agentic-access/pubchem-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pubchem-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pubchem/security/pubchem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pubchem-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nlm.nih.gov/web_policies.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nlm.nih.gov/privacy.html
- group: operate
  title: ''
  type: Status
  url: https://pubchem.ncbi.nlm.nih.gov/
- group: operate
  title: ''
  type: Support
  url: https://support.nlm.nih.gov/
- group: start
  title: ''
  type: Signup
  url: https://www.ncbi.nlm.nih.gov/account/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ncbi
- group: company
  title: ''
  type: Blog
  url: https://pubchemblog.wordpress.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pubchem.ncbi.nlm.nih.gov/docs/
- group: operate
  title: ''
  type: FAQ
  url: https://pubchem.ncbi.nlm.nih.gov/docs/faq
- group: operate
  title: ''
  type: RateLimits
  url: https://pubchem.ncbi.nlm.nih.gov/docs/programmatic-access#section=Request-Volume-Limitations
- group: commercial
  href: https://artifacts.apis.io/pubchem/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/pubchem/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pubchem/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
created: '2026-06-13'
description: PubChem is NCBI's open chemistry database containing information on more than 100 million chemical compounds. It provides REST and view APIs for searching chemical structures, retrieving molecular properties, bioactivity data, safety information, and drug information. PubChem integrates data from hundreds of data sources and is freely accessible without authentication for standard use.
examples:
- key_count: 4
  name: Get Compound By Cid
  slug: get-compound-by-cid
- key_count: 4
  name: Get Compound By Name
  slug: get-compound-by-name
- key_count: 4
  name: Get Compound Synonyms
  slug: get-compound-synonyms
- key_count: 4
  name: Substructure Search
  slug: substructure-search
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://pubchem.ncbi.nlm.nih.gov/favicon.ico
json_schemas:
- name: PubChem Compound Properties
  property_count: 1
  slug: compound-properties
jsonld:
- class_count: 21
  name: Pubchem Context
  property_count: 0
  slug: pubchem
layout: provider
modified: '2026-06-13'
name: PubChem
nav: Providers
network: true
overview: 'PubChem publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Compounds API, Structure Search API, Utilities API, and 4 more. Tagged areas include Chemistry, Chemical Compounds, Drug Discovery, Bioassay, and Life Sciences.


  The PubChem catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PubChem''s developer surface includes status page, support, signup flow, GitHub presence, engineering blog, documentation, FAQ, and 9 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 12
rate_limits:
- limit_count: 4
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PubChem — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: pubchem-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.29
      facet: regulatory
      mean: 12.1
      score: 10.2
      weight: 0.15
    base: 33.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 59.3
    developer_ergonomics: 14.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 33.1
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
    regime: Health
    regime_id: health
    score: 10.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pubchem/pubchem-2026-06-20T192236.png
security:
- kind: domain-security
  name: PubChem Domain Security
  slug: pubchem-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pubchem
tags:
- Chemistry
- Chemical Compounds
- Drug Discovery
- Bioassay
- Life Sciences
- NCBI
- Bioinformatics
website: https://www.nih.gov/
---
