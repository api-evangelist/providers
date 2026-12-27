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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: CMT Cloud, Worldsensing's cloud management software, gathers data from multiple gateways and supports data export to third-party tools "in the most common industry-standard file transfer protocols FTP
  name: Worldsensing CMT Cloud API
  slug: worldsensing-cmt-cloud-api
- description: Worldsensing API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Worldsensing API
  slug: worldsensing-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/worldsensing/rules/worldsensing-rules.yml
  title: ''
  type: Spectral
  url: rules/worldsensing-rules.yml
- group: design
  href: https://artifacts.apis.io/worldsensing/json-ld/worldsensing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/worldsensing-context.jsonld
- group: design
  href: https://artifacts.apis.io/worldsensing/vocabulary/worldsensing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/worldsensing-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/worldsensing/data-model/worldsensing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worldsensing-data-model.yml
- group: auth
  href: https://artifacts.apis.io/worldsensing/authentication/worldsensing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/worldsensing-authentication.yml
- group: design
  href: https://artifacts.apis.io/worldsensing/conformance/worldsensing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worldsensing-conformance.yml
- group: agent
  href: https://artifacts.apis.io/worldsensing/llms/worldsensing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worldsensing-llms.txt
- group: other
  href: https://artifacts.apis.io/worldsensing/hosts/worldsensing-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/worldsensing-hosts.yml
- group: build
  href: https://artifacts.apis.io/worldsensing/integrations/worldsensing-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/worldsensing-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/worldsensing/vendors/worldsensing-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/worldsensing-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/conversations/getting-started/key-concepts
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zendesk.com/
- group: auth
  href: https://artifacts.apis.io/worldsensing/security/worldsensing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldsensing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.worldsensing.com/
- group: operate
  title: ''
  type: Support
  url: https://worldsensing.zendesk.com/
- group: company
  title: ''
  type: Blog
  url: https://www.worldsensing.com/news/
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://www.worldsensing.com/knowledge-center/
- group: company
  title: ''
  type: AboutUs
  url: https://www.worldsensing.com/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://www.worldsensing.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://cmt.wocs3.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/worldsensing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/worldsensing/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@WorldsensingChannel
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.worldsensing.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.worldsensing.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.worldsensing.com/compliance-corporate-responsibility/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.worldsensing.com/quality-and-security-policy/
created: '2026-12-25'
description: Worldsensing is a Barcelona-founded industrial IoT company specializing in wireless remote monitoring of large-scale civil infrastructure. Its edge devices (vibrating wire, analog and digital data acquisition nodes, tiltmeters, laser tilt meters, GNSS and vibration meters), gateways and the CMT Edge and CMT Cloud management software serve geotechnical, structural, environmental and geospatial monitoring in mining, construction, rail, transport and infrastructure. CMT Cloud exports data to third-party tools via FTP/FTPS, MQTT and an API, according to the company's management software page; no public API reference was found.
image: https://www.worldsensing.com/wp-content/uploads/2024/09/Home-Feature-Image.png
json_schemas:
- name: GetV2DealsResponse
  property_count: 2
  slug: worldsensing-get-v2-deals-response
- name: GetV2LeadsResponse
  property_count: 2
  slug: worldsensing-get-v2-leads-response
- name: PostV2DealsUpsertResponse
  property_count: 2
  slug: worldsensing-post-v2-deals-upsert-response
- name: PostV2LeadsResponse
  property_count: 2
  slug: worldsensing-post-v2-leads-response
- name: PostV2LeadsUpsertResponse
  property_count: 2
  slug: worldsensing-post-v2-leads-upsert-response
- name: PutV2DealsIdRequest
  property_count: 16
  slug: worldsensing-put-v2-deals-id-request
jsonld:
- class_count: 45
  name: Worldsensing Context
  property_count: 67
  slug: worldsensing-context
layout: provider
modified: '2026-12-25'
name: Worldsensing
nav: Providers
network: true
overview: 'Worldsensing is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Remote Monitoring, Geotechnical Monitoring, and Structural Health Monitoring.


  The Worldsensing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Worldsensing''s developer surface includes authentication, getting-started guide, documentation, support, engineering blog, YouTube channel, and 21 more developer resources.'
plans:
- name: Worldsensing Plans Pricing
  plan_count: 0
  slug: worldsensing-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Worldsensing Rate Limits
  slug: worldsensing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Worldsensing API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 1
  slug: worldsensing-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 12.1
      score: 24.2
      weight: 0.15
    base: 32.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.67
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Worldsensing Authentication
  slug: worldsensing-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Worldsensing Domain Security
  slug: worldsensing-domain-security
  summary_line: TLSv1.3 · DMARC
slug: worldsensing
tags:
- Company
- IoT
- Remote Monitoring
- Geotechnical Monitoring
- Structural Health Monitoring
- Mining
- Construction
- Infrastructure
- Wireless Sensors
website: https://www.worldsensing.com/
---
