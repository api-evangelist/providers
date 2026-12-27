---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Concentriq REST API exposes whole-slide images, annotations, regions of interest, users, and clinical/case data on Proscia's open, API-first digital pathology platform. Authentication is via a Con
  name: Concentriq Platform API
  slug: concentriq-platform-api
- description: 'Concentriq Embeddings is Proscia''s foundation-model API. It extracts rich visual feature vectors (embeddings) at any magnification from whole-slide images in Concentriq LS using widely used pathology '
  name: Concentriq Embeddings API
  slug: concentriq-embeddings-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://proscia.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.proscia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://proscia.com/build-on-concentriq/
- group: docs
  title: ''
  type: Documentation
  url: https://proscia.com/build-on-concentriq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Proscia
- group: company
  title: ''
  type: Blog
  url: https://proscia.com/blog/
- group: start
  title: ''
  type: Login
  url: https://cloud.proscia.com/
- group: start
  title: ''
  type: SignUp
  url: https://proscia.com/demo
- group: operate
  title: ''
  type: Support
  url: https://supportteam.concentriq.proscia.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://proscia.com/whats-new-in-concentriq-ap/
- group: auth
  title: ''
  type: Compliance
  url: https://proscia.com/press-releases/proscia-achieves-soc-2-type-ii-certification-strengthening-enterprise-trust/
- group: auth
  href: https://artifacts.apis.io/proscia/authentication/proscia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proscia-authentication.yml
- group: build
  href: https://artifacts.apis.io/proscia/packages/proscia-packages.yml
  title: ''
  type: Packages
  url: packages/proscia-packages.yml
- group: build
  href: https://artifacts.apis.io/proscia/packages/proscia-packages.yml
  title: ''
  type: SDKs
  url: packages/proscia-packages.yml
- group: agent
  href: https://artifacts.apis.io/proscia/mcp/proscia-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/proscia-mcp.yml
- group: design
  href: https://artifacts.apis.io/proscia/conformance/proscia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proscia-conformance.yml
- group: design
  href: https://artifacts.apis.io/proscia/conventions/proscia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proscia-conventions.yml
- group: operate
  href: https://artifacts.apis.io/proscia/changelog/proscia-changelog.yml
  title: Concentriq release notes (artifact)
  type: ChangeLog
  url: changelog/proscia-changelog.yml
- group: auth
  href: https://artifacts.apis.io/proscia/security/proscia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proscia-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/proscia/llms/proscia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proscia-llms.txt
- group: other
  href: https://artifacts.apis.io/proscia/compliance/proscia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/proscia-compliance.yml
created: '2026-07-17'
description: 'Proscia is a digital pathology software company whose Concentriq platform powers AI-driven precision medicine and diagnostic pathology for clinical laboratories, pharmaceutical and biotech R&D, CROs, and academic research organizations. Concentriq is an open, API-first platform: its REST API, Custom APIs, SDK, Model Context Protocol (MCP) data backbone, Concentriq Embeddings foundation-model API, Compute service, and Analysis API let developers and data scientists manage whole-slide images, annotations, and clinical data and build next-generation pathology AI. Proscia is SOC 2 Type II, ISO 27001, and ISO 13485 certified, HIPAA- and GDPR-aligned, and ships FDA 510(k)-cleared and CE-IVDR-marked diagnostic products (Concentriq AP-Dx).'
image: https://avatars.githubusercontent.com/u/6182466?v=4
layout: provider
mcp_servers:
- description: ''
  name: Proscia MCP Server
  slug: concentriq
modified: '2026-10-06'
name: Proscia
nav: Providers
network: true
overview: 'Proscia is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Pathology, Pathology, and Life Sciences.


  Proscia''s developer surface includes documentation, engineering blog, signup flow, support, changelog, authentication, and 15 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 12.1
      score: 19.4
      weight: 0.15
    base: 23.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.08
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 25.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proscia/proscia-2026-09-02T152212.png
security:
- kind: authentication
  name: Proscia Authentication
  slug: proscia-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Proscia Domain Security
  slug: proscia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proscia
tags:
- Company
- Healthcare
- Digital Pathology
- Pathology
- Life Sciences
- Precision Medicine
- Artificial Intelligence
- Medical Imaging
- Whole Slide Imaging
- Foundation Models
- Diagnostics
website: https://www.proscia.com/
---
