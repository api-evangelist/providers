---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 3
  name: Opentrons Agentic Access
  operation_count: 29
  slug: opentrons-agentic-access
  summary_line: 29 operations · 12 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: The Opentrons Python Protocol API is an open-source Python framework for writing automated biology lab protocols that run on Opentrons Flex and OT-2 robots. It provides programmatic control over pipet
  name: Opentrons Python Protocol API
  slug: opentrons-python-protocol-api
- baseURL: http://{ROBOT_IP}:31950
  baseurl_source: declared
  description: Query attached pipettes and grippers
  name: Opentrons Attached Instruments API
  slug: opentrons-attached-instruments-api
- baseURL: http://{ROBOT_IP}:31950
  baseurl_source: declared
  description: Query attached hardware modules
  name: Opentrons Attached Modules API
  slug: opentrons-attached-modules-api
- baseURL: http://{ROBOT_IP}:31950
  baseurl_source: declared
  description: Configure the Flex robot deck
  name: Opentrons Flex Deck Configuration API
  slug: opentrons-flex-deck-configuration-api
- baseURL: http://{ROBOT_IP}:31950
  baseurl_source: declared
  description: Robot server health and status endpoints
  name: Opentrons Health API
  slug: opentrons-health-api
- baseURL: http://{ROBOT_IP}:31950
  baseurl_source: declared
  description: Upload, manage, and analyze protocols
  name: Opentrons Protocol Management API
  slug: opentrons-protocol-management-api
- baseURL: http://{ROBOT_IP}:31950
  baseurl_source: declared
  description: Robot-level control including estop and door status
  name: Opentrons Robot API
  slug: opentrons-robot-api
- baseURL: http://{ROBOT_IP}:31950
  baseurl_source: declared
  description: Create and control protocol runs
  name: Opentrons Run Management API
  slug: opentrons-run-management-api
- baseURL: http://{ROBOT_IP}:31950
  baseurl_source: declared
  description: Stateless atomic liquid handling commands
  name: Opentrons Simple Commands API
  slug: opentrons-simple-commands-api
- baseURL: http://{ROBOT_IP}:31950
  baseurl_source: declared
  description: System time and robot control
  name: Opentrons System Control API
  slug: opentrons-system-control-api
artifact_total: 29
collections:
- collection_type: open
  name: Opentrons HTTP Attached Instruments API
  slug: open-opentrons-attached-instruments-api
- collection_type: open
  name: Opentrons HTTP Attached Instruments Attached Modules API
  slug: open-opentrons-attached-modules-api
- collection_type: open
  name: Opentrons HTTP Attached Instruments Flex Deck Configuration API
  slug: open-opentrons-flex-deck-configuration-api
- collection_type: open
  name: Opentrons HTTP Attached Instruments Health API
  slug: open-opentrons-health-api
- collection_type: open
  name: Opentrons HTTP Attached Instruments Protocol Management API
  slug: open-opentrons-protocol-management-api
- collection_type: open
  name: Opentrons HTTP Attached Instruments Robot API
  slug: open-opentrons-robot-api
- collection_type: open
  name: Opentrons HTTP Attached Instruments Run Management API
  slug: open-opentrons-run-management-api
- collection_type: open
  name: Opentrons HTTP Attached Instruments Simple Commands API
  slug: open-opentrons-simple-commands-api
- collection_type: open
  name: Opentrons HTTP Attached Instruments System Control API
  slug: open-opentrons-system-control-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Opentrons/opentrons/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Opentrons/opentrons/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Opentrons/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Opentrons/opentrons/blob/edge/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/Opentrons/opentrons/blob/edge/LICENSE
- group: agent
  href: https://artifacts.apis.io/opentrons/agentic-access/opentrons-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opentrons-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opentrons/security/opentrons-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentrons-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opentrons.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opentrons.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://opentrons.com/pythonapi
- group: company
  title: ''
  type: News
  url: https://opentrons.com/about/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opentrons
- group: operate
  title: ''
  type: Support
  url: https://support.opentrons.com/
- group: operate
  title: ''
  type: Contact
  url: https://opentrons.com/contact-support
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opentrons-labworks-inc.
- group: other
  title: ''
  type: X
  url: https://twitter.com/opentrons
- group: build
  title: ''
  type: ProtocolLibrary
  url: https://protocols.opentrons.com/
- group: build
  title: ''
  type: LabwareLibrary
  url: https://labware.opentrons.com/
- group: other
  title: ''
  type: ProtocolDesigner
  url: https://designer.opentrons.com/
- group: commercial
  href: https://artifacts.apis.io/opentrons/plans/opentrons-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opentrons-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opentrons/rate-limits/opentrons-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opentrons-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opentrons/finops/opentrons-finops.yml
  title: ''
  type: FinOps
  url: finops/opentrons-finops.yml
- group: commercial
  href: https://artifacts.apis.io/opentrons/terms/opentrons-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opentrons-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/opentrons/data-license/opentrons-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opentrons-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opentrons/flex-testing-agent
created: '2026-06-13'
description: Opentrons is a lab automation platform providing a REST HTTP API and Python Protocol API for controlling liquid handling robots such as the Opentrons Flex and OT-2. Developers can programmatically manage protocols, control pipettes, run liquid handling workflows, manage labware, and integrate biology lab automation into their applications. The HTTP API operates on-robot over a local network and exposes OpenAPI-defined endpoints for protocol upload, run management, atomic liquid handling commands, and hardware control.
examples:
- key_count: 3
  name: Atomic Liquid Handling
  slug: atomic-liquid-handling
- key_count: 4
  name: Create Run From Protocol
  slug: create-run-from-protocol
finops:
- has_sources: false
  method: generated
  name: Opentrons Finops
  primary_unit: ''
  service_category: ''
  slug: opentrons-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opentrons.png
json_schemas:
- name: Opentrons Command
  property_count: 12
  slug: opentrons-command
- name: Opentrons Run
  property_count: 13
  slug: opentrons-run
layout: provider
modified: '2026-06-13'
name: Opentrons
nav: Providers
network: true
overview: 'Opentrons publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Attached Instruments API, Attached Modules API, Flex Deck Configuration API, and 7 more. Tagged areas include Lab Automation, Liquid Handling, Robotics, Biology, and Life Sciences.


  The Opentrons catalog on APIs.io includes 1 Spectral governance ruleset.


  Opentrons'' developer surface includes documentation, getting-started guide, product news, support, and 21 more developer resources.'
plans:
- name: Opentrons Plans Pricing
  plan_count: 4
  slug: opentrons-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Opentrons Rate Limits
  slug: opentrons-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Opentrons — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: opentrons-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    - against: base
      contribution: 3.12
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.55
  coverage:
    artifact_dirs: 18
    catalog_earned: 43.3
    catalog_earned_first_party: 0.0
    catalog_gap: 71.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 54.1
    developer_ergonomics: 36.5
    discoverability: 67.9
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opentrons/opentrons-2026-06-20T191056.png
security:
- kind: domain-security
  name: Opentrons Domain Security
  slug: opentrons-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opentrons
tags:
- Lab Automation
- Liquid Handling
- Robotics
- Biology
- Life Sciences
- Protocol Management
- Hardware Control
- Open Source
website: https://opentrons.com/
---
