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
  - '{''url'': ''https://www.demisto.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.paloaltonetworks.com/cortex/cortex-xsoar — a different registrable domain (demisto.com -> paloaltonetworks.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 2
  name: Demisto Agentic Access
  operation_count: 75
  slug: demisto-agentic-access
  summary_line: 75 operations · 55 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Automation API from Demisto — 5 operation(s) for automation.
  name: Demisto Automation API
  slug: demisto-automation-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Classifier API from Demisto — 1 operation(s) for classifier.
  name: Demisto Classifier API
  slug: demisto-classifier-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Contentpacks API from Demisto — 1 operation(s) for contentpacks.
  name: Demisto Contentpacks API
  slug: demisto-contentpacks-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Dashboards API from Demisto — 1 operation(s) for dashboards.
  name: Demisto Dashboards API
  slug: demisto-dashboards-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Entry API from Demisto — 8 operation(s) for entry.
  name: Demisto Entry API
  slug: demisto-entry-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Evidence API from Demisto — 3 operation(s) for evidence.
  name: Demisto Evidence API
  slug: demisto-evidence-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Incident API from Demisto — 8 operation(s) for incident.
  name: Demisto Incident API
  slug: demisto-incident-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Incidentfields API from Demisto — 2 operation(s) for incidentfields.
  name: Demisto Incidentfields API
  slug: demisto-incidentfields-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Incidents API from Demisto — 1 operation(s) for incidents.
  name: Demisto Incidents API
  slug: demisto-incidents-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Incidenttype API from Demisto — 1 operation(s) for incidenttype.
  name: Demisto Incidenttype API
  slug: demisto-incidenttype-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Indicator API from Demisto — 3 operation(s) for indicator.
  name: Demisto Indicator API
  slug: demisto-indicator-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Indicators API from Demisto — 8 operation(s) for indicators.
  name: Demisto Indicators API
  slug: demisto-indicators-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Inv Playbook API from Demisto — 11 operation(s) for inv playbook.
  name: Demisto Inv Playbook API
  slug: demisto-inv-playbook-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Investigations API from Demisto — 1 operation(s) for investigations.
  name: Demisto Investigations API
  slug: demisto-investigations-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Layouts API from Demisto — 1 operation(s) for layouts.
  name: Demisto Layouts API
  slug: demisto-layouts-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Playbook API from Demisto — 1 operation(s) for playbook.
  name: Demisto Playbook API
  slug: demisto-playbook-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Report API from Demisto — 1 operation(s) for report.
  name: Demisto Report API
  slug: demisto-report-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Reports API from Demisto — 4 operation(s) for reports.
  name: Demisto Reports API
  slug: demisto-reports-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Reputation API from Demisto — 1 operation(s) for reputation.
  name: Demisto Reputation API
  slug: demisto-reputation-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Settings API from Demisto — 3 operation(s) for settings.
  name: Demisto Settings API
  slug: demisto-settings-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Statistics API from Demisto — 2 operation(s) for statistics.
  name: Demisto Statistics API
  slug: demisto-statistics-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Widgets API from Demisto — 3 operation(s) for widgets.
  name: Demisto Widgets API
  slug: demisto-widgets-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The API Keys API from Demisto — 1 operation(s) for api keys.
  name: Demisto API Keys API
  slug: demisto-api-keys-api
- baseURL: https://xsoar.pan.dev
  baseurl_source: declared
  description: The Incident Types API from Demisto — 1 operation(s) for incident types.
  name: Demisto Incident Types API
  slug: demisto-incident-types-api
artifact_total: 54
collections:
- collection_type: open
  name: Demisto Apikeys API
  slug: open-demisto-apikeys-api
- collection_type: open
  name: Demisto Apikeys Automation API
  slug: open-demisto-automation-api
- collection_type: open
  name: Demisto Apikeys Classifier API
  slug: open-demisto-classifier-api
- collection_type: open
  name: Demisto Apikeys Contentpacks API
  slug: open-demisto-contentpacks-api
- collection_type: open
  name: Demisto Apikeys Dashboards API
  slug: open-demisto-dashboards-api
- collection_type: open
  name: Demisto Apikeys Entry API
  slug: open-demisto-entry-api
- collection_type: open
  name: Demisto Apikeys Evidence API
  slug: open-demisto-evidence-api
- collection_type: open
  name: Demisto Apikeys Incident API
  slug: open-demisto-incident-api
- collection_type: open
  name: Demisto Apikeys Incidentfields API
  slug: open-demisto-incidentfields-api
- collection_type: open
  name: Demisto Apikeys Incidents API
  slug: open-demisto-incidents-api
- collection_type: open
  name: Demisto Apikeys Incidenttype API
  slug: open-demisto-incidenttype-api
- collection_type: open
  name: Demisto Apikeys Incidenttypes API
  slug: open-demisto-incidenttypes-api
- collection_type: open
  name: Demisto Apikeys Indicator API
  slug: open-demisto-indicator-api
- collection_type: open
  name: Demisto Apikeys Indicators API
  slug: open-demisto-indicators-api
- collection_type: open
  name: Demisto Apikeys Inv Playbook API
  slug: open-demisto-inv-playbook-api
- collection_type: open
  name: Demisto Apikeys Investigations API
  slug: open-demisto-investigations-api
- collection_type: open
  name: Demisto Apikeys Layouts API
  slug: open-demisto-layouts-api
- collection_type: open
  name: Demisto Apikeys Playbook API
  slug: open-demisto-playbook-api
- collection_type: open
  name: Demisto Apikeys Report API
  slug: open-demisto-report-api
- collection_type: open
  name: Demisto Apikeys Reports API
  slug: open-demisto-reports-api
- collection_type: open
  name: Demisto Apikeys Reputation API
  slug: open-demisto-reputation-api
- collection_type: open
  name: Demisto Apikeys Settings API
  slug: open-demisto-settings-api
- collection_type: open
  name: Demisto Apikeys Statistics API
  slug: open-demisto-statistics-api
- collection_type: open
  name: Demisto Apikeys Widgets API
  slug: open-demisto-widgets-api
common:
- group: other
  href: https://artifacts.apis.io/demisto/capabilities/demisto-capability-edges.yml
  title: Demisto Business Capability Map
  type: CapabilityMap
  url: capabilities/demisto-capability-edges.yml
- group: other
  title: Palo Alto Networks
  type: ParentCompany
  url: https://apis.io/providers/palo-alto-networks/
- group: other
  href: https://artifacts.apis.io/demisto/overlays/demisto-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demisto-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.demisto.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://xsoar.pan.dev
- group: docs
  title: ''
  type: Documentation
  url: https://xsoar.pan.dev/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://xsoar.pan.dev/docs/reference/api/demisto-class
- group: start
  title: ''
  type: GettingStarted
  url: https://docs-cortex.paloaltonetworks.com/r/Cortex-XSOAR/8/Cortex-XSOAR-Administrator-Guide/Get-Started-with-APIs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/demisto
- group: auth
  href: https://artifacts.apis.io/demisto/authentication/demisto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/demisto-authentication.yml
- group: agent
  href: https://artifacts.apis.io/demisto/agentic-access/demisto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/demisto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/demisto/security/demisto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demisto-domain-security.yml
- group: build
  href: https://artifacts.apis.io/demisto/packages/demisto-packages.yml
  title: ''
  type: Packages
  url: packages/demisto-packages.yml
- group: build
  href: https://artifacts.apis.io/demisto/packages/demisto-packages.yml
  title: ''
  type: SDKs
  url: packages/demisto-packages.yml
- group: build
  href: https://artifacts.apis.io/demisto/cli/demisto-cli.yml
  title: ''
  type: CLI
  url: cli/demisto-cli.yml
- group: agent
  href: https://artifacts.apis.io/demisto/mcp/demisto-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/demisto-mcp.yml
- group: agent
  href: https://artifacts.apis.io/demisto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/demisto/conventions/demisto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/demisto-conventions.yml
- group: design
  href: https://artifacts.apis.io/demisto/errors/demisto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/demisto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/demisto/data-model/demisto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/demisto-data-model.yml
- group: design
  href: https://artifacts.apis.io/demisto/conformance/demisto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/demisto-conformance.yml
- group: design
  href: https://artifacts.apis.io/demisto/lifecycle/demisto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/demisto-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paloaltonetworks.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://xsoar.pan.dev/docs/reference/integrations/demisto-rest-api
- group: operate
  href: https://artifacts.apis.io/demisto/changelog/demisto-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/demisto-changelog.yml
- group: agent
  href: https://artifacts.apis.io/demisto/llms/demisto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/demisto-llms.txt
created: '2026-07-17'
description: Demisto is a Security Orchestration, Automation, and Response (SOAR) platform that unifies incident case management, playbook-driven automation, real-time analyst collaboration (the "War Room"), and threat-intelligence management. Founded as an independent security startup backed by Accel and Greylock, Demisto was acquired by Palo Alto Networks in 2019 for roughly $560M and rebranded as Cortex XSOAR; the demisto.com domain now redirects to the Cortex XSOAR product. The Demisto REST API exposes incidents, war-room entries, evidence, threat indicators, and automation scripts programmatically, with a Swagger 2.0 specification, an official Python client (demisto-py), and a content-development SDK/CLI (demisto-sdk). This API Evangelist profile was enriched from the provider's public developer surface (xsoar.pan.dev, docs-cortex.paloaltonetworks.com, and the github.com/demisto organization).
image: https://avatars.githubusercontent.com/u/11011767?v=4
layout: provider
modified: '2026-07-18'
name: Demisto
nav: Providers
network: true
overview: 'Demisto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Automation API, Classifier API, Contentpacks API, and 21 more. Tagged areas include Company, Security, SOAR, Incident Response, and Threat Intelligence.


  The Demisto catalog on APIs.io includes 1 Spectral governance ruleset.


  Demisto''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, changelog, and 20 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Demisto API Rules
  rule_count: 56
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 14
  slug: demisto-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 37.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.33
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 45.0
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 38.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/demisto/demisto-2026-07-25T211711.png
security:
- kind: authentication
  name: Demisto Authentication
  slug: demisto-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Demisto Domain Security
  slug: demisto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Create an incident and add investigation entries
  slug: demisto-create-incident-and-investigate
  url: https://artifacts.apis.io/demisto/skills/demisto-create-incident-and-investigate.md
- name: Manage threat indicators
  slug: demisto-manage-threat-indicators
  url: https://artifacts.apis.io/demisto/skills/demisto-manage-threat-indicators.md
slug: demisto
tags:
- Company
- Security
- SOAR
- Incident Response
- Threat Intelligence
- Security Automation
website: https://www.demisto.com
---
