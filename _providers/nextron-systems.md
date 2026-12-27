---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nextron Systems Agentic Access
  operation_count: 7
  slug: nextron-systems-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- description: The Analysis Cockpit (v4) API; per the manual, "The API documentation has been integrated into the web interface. You can find it in the top right corner's help menu." The reference is served only ins
  name: Analysis Cockpit API
  slug: analysis-cockpit-api
- description: The (Master) Management Center API; per the ASGARD manual it "is documented in the API Documentation section and resembles the API in Management Centers", i.e. inside the appliance web UI, so no publi
  name: ASGARD Management Center API
  slug: asgard-management-center-api
- baseURL: http://localhost:8080/api/v1
  baseurl_source: declared
  description: Endpoints to retrieve information about the running THOR instance
  name: Nextron Systems Info API
  slug: nextron-systems-info-api
- baseURL: http://localhost:8080/api/v1
  baseurl_source: declared
  description: Endpoints to retrieve results of asynchronous scans
  name: Nextron Systems Results API
  slug: nextron-systems-results-api
- baseURL: http://localhost:8080/api/v1
  baseurl_source: declared
  description: Endpoints to scan files with THOR
  name: Nextron Systems Scan API
  slug: nextron-systems-scan-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/nextron-systems/capabilities/nextron-systems-capability-edges.yml
  title: Nextron Systems Business Capability Map
  type: CapabilityMap
  url: capabilities/nextron-systems-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nextron-systems/agentic-access/nextron-systems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nextron-systems-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nextron-systems/rules/nextron-systems-thunderstorm-openapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/nextron-systems-thunderstorm-openapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/nextron-systems/rules/nextron-systems-rules.yml
  title: ''
  type: Spectral
  url: rules/nextron-systems-rules.yml
- group: design
  href: https://artifacts.apis.io/nextron-systems/json-ld/nextron-systems-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nextron-systems-context.jsonld
- group: design
  href: https://artifacts.apis.io/nextron-systems/vocabulary/nextron-systems-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nextron-systems-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nextron-systems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nextron-systems/data-model/nextron-systems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nextron-systems-data-model.yml
- group: build
  href: https://artifacts.apis.io/nextron-systems/cli/nextron-systems-cli.yml
  title: ''
  type: CLI
  url: cli/nextron-systems-cli.yml
- group: design
  href: https://artifacts.apis.io/nextron-systems/conventions/nextron-systems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nextron-systems-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nextron-systems/authentication/nextron-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nextron-systems-authentication.yml
- group: operate
  href: https://artifacts.apis.io/nextron-systems/lifecycle/nextron-systems-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nextron-systems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nextron-systems/lifecycle/nextron-systems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nextron-systems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nextron-systems/errors/nextron-systems-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nextron-systems-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nextron-systems/conformance/nextron-systems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nextron-systems-conformance.yml
- group: other
  href: https://artifacts.apis.io/nextron-systems/overlays/nextron-systems-thunderstorm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nextron-systems-thunderstorm-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nextron-systems/llms/nextron-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nextron-systems-llms.txt
- group: other
  href: https://artifacts.apis.io/nextron-systems/hosts/nextron-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextron-systems-hosts.yml
- group: build
  href: https://artifacts.apis.io/nextron-systems/packages/nextron-systems-packages.yml
  title: ''
  type: SDKs
  url: packages/nextron-systems-packages.yml
- group: build
  href: https://artifacts.apis.io/nextron-systems/packages/nextron-systems-packages.yml
  title: ''
  type: Packages
  url: packages/nextron-systems-packages.yml
- group: auth
  href: https://artifacts.apis.io/nextron-systems/security/nextron-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextron-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nextron-systems.com/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/NextronSystems/thunderstorm-openapi/blob/10b0ca0f8b85a02facf67ef5f07131e239ba460d/.spectral.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://www.nextron-systems.com/resources/manuals/
- group: company
  title: ''
  type: Blog
  url: https://www.nextron-systems.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nextron-systems.com/get-started/
- group: operate
  title: ''
  type: Support
  url: https://support.nextron-systems.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.nextron-systems.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NextronSystems
- group: start
  title: ''
  type: Login
  url: https://portal.nextron-systems.com/
- group: other
  title: ''
  type: FeatureRequests
  url: https://feature-request.nextron-systems.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.nextron-systems.com/category/press/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nextron-systems.com/privacy/
- group: other
  title: ''
  type: Imprint
  url: https://www.nextron-systems.com/imprint/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nextron-systems
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/nextronsystems
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC9lFYoA9MAFhnAzX-AtXFxw
- group: other
  href: https://artifacts.apis.io/nextron-systems/privacy/nextron-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nextron-systems-privacy-policy.yml
created: '2026-10-09'
description: Nextron Systems (Nextron Systems GmbH) builds automated forensic analysis and compromise assessment tooling under the tagline "We Detect Hackers". Its products include the THOR scanner, THOR Lite, THOR Cloud, THOR Thunderstorm (a web service that scans uploaded samples, with an OpenAPI description published on GitHub), ASGARD Management Center, Analysis Cockpit and the Aurora agent, used to uncover traces of hacking activity, configuration backdoors and obfuscated malware across diverse systems including legacy and edge devices.
image: https://www.nextron-systems.com/wp-content/uploads/2025/10/social-media-large-image-3.png
json_schemas:
- name: AsyncResult
  property_count: 2
  slug: nextron-systems-async-result
- name: SampleIdObj
  property_count: 1
  slug: nextron-systems-sample-id-obj
- name: ThorReport
  property_count: 0
  slug: nextron-systems-thor-report
- name: ThunderstormInfo
  property_count: 6
  slug: nextron-systems-thunderstorm-info
- name: ThunderstormStatus
  property_count: 4
  slug: nextron-systems-thunderstorm-status
jsonld:
- class_count: 7
  name: Nextron Systems Context
  property_count: 19
  slug: nextron-systems-context
layout: provider
modified: '2026-10-09'
name: Nextron Systems
nav: Providers
network: true
overview: 'Nextron Systems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Info API, Results API, Scan API, and 2 more. Tagged areas include Company, Cybersecurity, Forensics, Compromise Assessment, and Threat Detection.


  The Nextron Systems catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Nextron Systems'' developer surface includes CLI, authentication, documentation, engineering blog, getting-started guide, support, YouTube channel, and 31 more developer resources.'
plans:
- name: Nextron Systems Plans Pricing
  plan_count: 0
  slug: nextron-systems-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Nextron Systems Rate Limits
  slug: nextron-systems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Nextron Systems API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: nextron-systems-rules
- authorship: provider
  effective_rule_count: 83
  extends:
  - spectral:oas
  - spectral:asyncapi
  - spectral:arazzo
  - '@ibm-cloud/openapi-ruleset'
  name: Nextron Systems — thunderstorm openapi rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 8
    warn: 0
  slug: nextron-systems-thunderstorm-openapi-spectral-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.23
  coverage:
    artifact_dirs: 31
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 14.4
    contract_quality: 58.8
    developer_ergonomics: 57.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nextron-systems/nextron-systems-2026-10-11T111556.png
security:
- kind: authentication
  name: Nextron Systems Authentication
  slug: nextron-systems-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Nextron Systems Domain Security
  slug: nextron-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: nextron-systems-monitor-instance
  slug: nextron-systems-monitor-instance
  url: https://artifacts.apis.io/nextron-systems/skills/nextron-systems-monitor-instance.md
- name: nextron-systems-scan-file
  slug: nextron-systems-scan-file
  url: https://artifacts.apis.io/nextron-systems/skills/nextron-systems-scan-file.md
slug: nextron-systems
tags:
- Company
- Cybersecurity
- Forensics
- Compromise Assessment
- Threat Detection
- Malware Analysis
- Incident Response
website: https://www.nextron-systems.com/
---
