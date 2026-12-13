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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 124
  human_in_the_loop: 0
  name: Scispot Agentic Access
  operation_count: 192
  slug: scispot-agentic-access
  summary_line: 192 operations · 124 acting
api_count: 3
apis:
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: The Scispot API - ELN API - Create API from Scispot — 5 operation(s) for scispot api - eln api - create.
  name: Scispot Scispot API - ELN API - Create API
  slug: scispot-scispot-api-eln-api-create-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: The Scispot API - ELN API - Delete API from Scispot — 3 operation(s) for scispot api - eln api - delete.
  name: Scispot Scispot API - ELN API - Delete API
  slug: scispot-scispot-api-eln-api-delete-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: The Scispot API - ELN API - Find API from Scispot — 5 operation(s) for scispot api - eln api - find.
  name: Scispot Scispot API - ELN API - Find API
  slug: scispot-scispot-api-eln-api-find-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: The Scispot API - ELN API - List API from Scispot — 7 operation(s) for scispot api - eln api - list.
  name: Scispot Scispot API - ELN API - List API
  slug: scispot-scispot-api-eln-api-list-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: '### Permissions Endpoint These endpoint allows you to list, add, remove useres from a private folder. #### **Notes**: - The owner of the API token must have Super Admin permissions - These endpoints o'
  name: Scispot Scispot API - ELN API - Permissions (Super Admin Only) API
  slug: scispot-scispot-api-eln-api-permissions-super-admin-only-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: The Scispot API - ELN API - Update API from Scispot — 10 operation(s) for scispot api - eln api - update.
  name: Scispot Scispot API - ELN API - Update API
  slug: scispot-scispot-api-eln-api-update-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: The Scispot API - FILES API API from Scispot — 3 operation(s) for scispot api - files api.
  name: Scispot Scispot API - FILES API
  slug: scispot-scispot-api-files-api-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: The Scispot API - LABFLOWS API API from Scispot — 3 operation(s) for scispot api - labflows api.
  name: Scispot Scispot API - LABFLOWS API
  slug: scispot-scispot-api-labflows-api-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: '#### Overview The following API calls are for the manipulation of Labsheets data. #### Terminology - **Labsheet** - A labsheet is a table that can be used to store and organize data. Labsheets can be '
  name: Scispot Scispot API - LABSHEETS (LIMS) API
  slug: scispot-scispot-api-labsheets-lims-api-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: The Scispot API - LOCATIONS API API from Scispot — 4 operation(s) for scispot api - locations api.
  name: Scispot Scispot API - LOCATIONS API
  slug: scispot-scispot-api-locations-api-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: '#### Overview The following API calls are for the manipulation of manifest data. #### Terminology - **Manifest** - A visual representation of a well plate.'
  name: Scispot Scispot API - MANIFESTS (PLATES, BOXES, RACKS) API
  slug: scispot-scispot-api-manifests-plates-boxes-racks-api-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: '#### Overview The following API calls are for the manipulation of DNA sequence data.'
  name: Scispot Scispot API - SEQUENCE API
  slug: scispot-scispot-api-sequence-api-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: The Scispot API - WEBHOOK API API from Scispot — 1 operation(s) for scispot api - webhook api.
  name: Scispot Scispot API - WEBHOOK API
  slug: scispot-scispot-api-webhook-api-api
- baseURL: https://cloudlab.scispot.io
  baseurl_source: declared
  description: The Scispot API API from Scispot — 89 operation(s) for scispot api.
  name: Scispot Scispot API
  slug: scispot-scispot-api-api
- description: Hosted remote Model Context Protocol server that lets an AI assistant work with a Scispot workspace conversationally across Labsheets, ELN, inventory, Labflows and media, with per-user OAuth sign-in a
  name: Scispot MCP Server
  slug: scispot-mcp-server
- baseURL: https://api.scispot.com/v1
  baseurl_source: declared
  description: Electronic Lab Notebook protocols and experimental records
  name: Scispot ELN API
  slug: scispot-eln-api
- baseURL: https://api.scispot.com/v1
  baseurl_source: declared
  description: LIMS-style structured data tables for registries, sample tracking, and assay data
  name: Scispot Labsheets API
  slug: scispot-labsheets-api
- baseURL: https://api.scispot.com/v1
  baseurl_source: declared
  description: Physical container management including plates, boxes, and racks
  name: Scispot Manifests API
  slug: scispot-manifests-api
- baseURL: https://api.scispot.com/v1
  baseurl_source: declared
  description: Sample lifecycle management including barcoding and metadata
  name: Scispot Samples API
  slug: scispot-samples-api
- baseURL: https://api.scispot.com/v1
  baseurl_source: declared
  description: Biological sequence management for DNA, RNA, and protein sequences
  name: Scispot Sequences API
  slug: scispot-sequences-api
artifact_total: 46
collections:
- collection_type: open
  name: Scispot ELN API
  slug: open-scispot-eln-api
- collection_type: open
  name: Scispot ELN Labsheets API
  slug: open-scispot-labsheets-api
- collection_type: open
  name: Scispot ELN Manifests API
  slug: open-scispot-manifests-api
- collection_type: open
  name: Scispot ELN Samples API
  slug: open-scispot-samples-api
- collection_type: open
  name: Scispot ELN Sequences API
  slug: open-scispot-sequences-api
- collection_type: open
  name: Scispot API
  slug: open-scispot
common:
- group: other
  href: https://artifacts.apis.io/scispot/capabilities/scispot-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/scispot-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/scispot/vocabulary/scispot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scispot-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scispot/agentic-access/scispot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scispot-agentic-access.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scispot.com/legal/privacy-policy
- group: design
  href: https://artifacts.apis.io/scispot/rules/scispot-rules.yml
  title: ''
  type: Spectral
  url: rules/scispot-rules.yml
- group: design
  href: https://artifacts.apis.io/scispot/rules/scispot-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/scispot-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/scispot/conventions/scispot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scispot-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.scispot.com/compliance
- group: design
  href: https://artifacts.apis.io/scispot/errors/scispot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scispot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scispot/conformance/scispot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scispot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scispot/llms/scispot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scispot-llms.txt
- group: other
  href: https://artifacts.apis.io/scispot/a2a/scispot-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scispot-a2a.yml
- group: auth
  href: https://artifacts.apis.io/scispot/well-known/scispot-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scispot-community-security.txt
- group: agent
  href: https://artifacts.apis.io/scispot/well-known/scispot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scispot-well-known.yml
- group: other
  href: https://artifacts.apis.io/scispot/hosts/scispot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scispot-hosts.yml
- group: other
  href: https://artifacts.apis.io/scispot/vendors/scispot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scispot-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scispot
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.scispot.com/release-notes/june-2023
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.scispot.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.scispot.com/api-reference/overview
- group: auth
  href: https://artifacts.apis.io/scispot/security/scispot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scispot-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/scispot/plans/scispot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scispot-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/scispot/finops/scispot-finops.yml
  title: ''
  type: FinOps
  url: finops/scispot-finops.yml
- group: auth
  href: https://artifacts.apis.io/scispot/security/scispot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scispot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scispot/authentication/scispot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scispot-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scispot
- group: company
  title: ''
  type: Website
  url: https://www.scispot.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scispot.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scispot.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.scispot.com/compbio
- group: company
  title: ''
  type: Blog
  url: https://www.scispot.com/blog
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.scispot.com/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.scispot.com/.well-known/skills/index.json
created: '2026-05-02'
description: Scispot is a cloud-native laboratory data platform and operating system for modern life science labs. It provides an API-first architecture combining Electronic Lab Notebook (ELN) and Laboratory Information Management System (LIMS) capabilities with over 250 pre-built instrument connectors and 7,000+ application integrations via its GLUE layer. Labs use Scispot to centralize and activate their data, automate experiment workflows, manage samples, sequences, and chemical structures programmatically, and integrate with clinical data standards including HL7 FHIR, HL7 v2, and ASTM protocols.
examples:
- key_count: 3
  name: Scispot Add Labsheet Row Example
  slug: scispot-add-labsheet-row-example
- key_count: 3
  name: Scispot List Labsheets Example
  slug: scispot-list-labsheets-example
finops:
- has_sources: false
  method: generated
  name: Scispot Finops
  primary_unit: request
  service_category: API
  slug: scispot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scispot.png
json_schemas:
- name: Scispot Labsheet
  property_count: 7
  slug: scispot-labsheet
- name: Scispot Biological Sequence
  property_count: 9
  slug: scispot-sequence
json_structures:
- name: Scispot Labsheet Structure
  property_count: 0
  slug: scispot-labsheet-structure
jsonld:
- class_count: 52
  name: Scispot Context
  property_count: 2
  slug: scispot-context
layout: provider
mcp_servers:
- description: Scispot's hosted remote MCP server connects an AI assistant to a Scispot workspace. The docs describe tools across Labsheets, ELN, Inventory (manifests, locations), Labflows and Media; tools that chan
  name: Scispot MCP Server
  slug: scispot-mcp-server
modified: '2026-05-19'
name: Scispot
nav: Providers
network: true
overview: 'Scispot publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Scispot API - ELN API - Create API, Scispot API - ELN API - Delete API, Scispot API - ELN API - Find API, and 17 more. Tagged areas include Laboratory, Life Sciences, LIMS, ELN, and Biotechnology.


  The Scispot catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Scispot''s developer surface includes changelog, getting-started guide, API reference, authentication, pricing, documentation, engineering blog, and 26 more developer resources.'
plans:
- name: Scispot Plans Pricing
  plan_count: 4
  slug: scispot-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Scispot Rate Limits
  slug: scispot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Scispot — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: scispot-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Scispot API Rules
  rule_count: 13
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 9
  slug: scispot-rules
score:
  band: strong
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 12.1
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 50.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.28
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 52.9
    discoverability: 90.0
    operational_transparency: 28.6
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 73.7
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/scispot/scispot-2026-06-20T193537.png
security:
- kind: authentication
  name: Scispot Authentication
  slug: scispot-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Scispot Domain Security
  slug: scispot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Scispot Trust Center
  slug: scispot-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
skill_count: 4
skills:
- name: scispot-add-labsheet-row
  slug: scispot-add-labsheet-row
- name: scispot-create-and-manage-sequence
  slug: scispot-create-and-manage-sequence
- name: scispot-create-and-retrieve-manifest
  slug: scispot-create-and-retrieve-manifest
- name: scispot-eln-manage-notebook-entries
  slug: scispot-eln-manage-notebook-entries
slug: scispot
tags:
- Laboratory
- Life Sciences
- LIMS
- ELN
- Biotechnology
- API-First
- Scientific Data
- Healthcare
website: https://www.scispot.com/
---
