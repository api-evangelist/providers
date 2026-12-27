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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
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
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Check Point Agentic Access
  operation_count: 24
  slug: checkpoint-agentic-access
  summary_line: 24 operations · 18 acting
api_count: 5
apis:
- description: REST API for centrally managing Check Point Quantum Spark SMB appliances including configuration and policy.
  name: Check Point Spark Management API
  slug: spark-management-api
- description: REST API for the Zero Touch deployment service that streamlines bring-up of new Check Point appliances.
  name: Check Point Zero Touch API
  slug: zero-touch-api
- description: REST API for the Check Point Threat Hunting (TH) platform exposing threat intelligence, indicators, and hunting queries.
  name: Check Point Threat Hunting API
  slug: th-api
- description: Management API for the CloudGuard WAF cloud-native web application and API protection product.
  name: Check Point CloudGuard WAF API
  slug: cloudguard-waf-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Access Rules API from Check Point — 2 operation(s) for access rules.
  name: Check Point Access Rules API
  slug: checkpoint-access-rules-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Cloud Accounts API from Check Point — 1 operation(s) for cloud accounts.
  name: Check Point Cloud Accounts API
  slug: checkpoint-cloud-accounts-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Compliance API from Check Point — 1 operation(s) for compliance.
  name: Check Point Compliance API
  slug: checkpoint-compliance-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Events API from Check Point — 1 operation(s) for events.
  name: Check Point Events API
  slug: checkpoint-events-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Findings API from Check Point — 1 operation(s) for findings.
  name: Check Point Findings API
  slug: checkpoint-findings-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Hosts API from Check Point — 2 operation(s) for hosts.
  name: Check Point Hosts API
  slug: checkpoint-hosts-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Identity API from Check Point — 2 operation(s) for identity.
  name: Check Point Identity API
  slug: checkpoint-identity-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Interfaces API from Check Point — 1 operation(s) for interfaces.
  name: Check Point Interfaces API
  slug: checkpoint-interfaces-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Login API from Check Point — 2 operation(s) for login.
  name: Check Point Login API
  slug: checkpoint-login-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The NAT Rules API from Check Point — 1 operation(s) for nat rules.
  name: Check Point NAT Rules API
  slug: checkpoint-nat-rules-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Networks API from Check Point — 1 operation(s) for networks.
  name: Check Point Networks API
  slug: checkpoint-networks-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Quarantine API from Check Point — 1 operation(s) for quarantine.
  name: Check Point Quarantine API
  slug: checkpoint-quarantine-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Routes API from Check Point — 1 operation(s) for routes.
  name: Check Point Routes API
  slug: checkpoint-routes-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Rulesets API from Check Point — 1 operation(s) for rulesets.
  name: Check Point Rulesets API
  slug: checkpoint-rulesets-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Services API from Check Point — 1 operation(s) for services.
  name: Check Point Services API
  slug: checkpoint-services-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The Sessions API from Check Point — 2 operation(s) for sessions.
  name: Check Point Sessions API
  slug: checkpoint-sessions-api
- baseURL: https://management.example.com/web_api
  baseurl_source: declared
  description: The System API from Check Point — 1 operation(s) for system.
  name: Check Point System API
  slug: checkpoint-system-api
artifact_total: 54
collections:
- collection_type: open
  name: Check Point CloudGuard Access Rules API
  slug: open-checkpoint-access-rules-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Cloud Accounts API
  slug: open-checkpoint-cloud-accounts-api
- collection_type: open
  name: Check Point CloudGuard API
  slug: open-checkpoint-cloudguard-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Compliance API
  slug: open-checkpoint-compliance-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Events API
  slug: open-checkpoint-events-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Findings API
  slug: open-checkpoint-findings-api
- collection_type: open
  name: Check Point Gaia API
  slug: open-checkpoint-gaia-api
- collection_type: open
  name: Check Point Harmony Email API
  slug: open-checkpoint-harmony-email-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Hosts API
  slug: open-checkpoint-hosts-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Identity API
  slug: open-checkpoint-identity-api
- collection_type: open
  name: Check Point Identity Awareness API
  slug: open-checkpoint-identity-awareness-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Interfaces API
  slug: open-checkpoint-interfaces-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Login API
  slug: open-checkpoint-login-api
- collection_type: open
  name: Check Point Management API
  slug: open-checkpoint-management-api
- collection_type: open
  name: Check Point CloudGuard Access Rules NAT Rules API
  slug: open-checkpoint-nat-rules-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Networks API
  slug: open-checkpoint-networks-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Quarantine API
  slug: open-checkpoint-quarantine-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Routes API
  slug: open-checkpoint-routes-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Rulesets API
  slug: open-checkpoint-rulesets-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Services API
  slug: open-checkpoint-services-api
- collection_type: open
  name: Check Point CloudGuard Access Rules Sessions API
  slug: open-checkpoint-sessions-api
- collection_type: open
  name: Check Point CloudGuard Access Rules System API
  slug: open-checkpoint-system-api
common:
- group: commercial
  href: https://artifacts.apis.io/checkpoint/plans/checkpoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkpoint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/checkpoint/rate-limits/checkpoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/checkpoint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/checkpoint/finops/checkpoint-finops.yml
  title: ''
  type: FinOps
  url: finops/checkpoint-finops.yml
- group: other
  href: https://artifacts.apis.io/checkpoint/capabilities/checkpoint-capability-edges.yml
  title: Check Point Business Capability Map
  type: CapabilityMap
  url: capabilities/checkpoint-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/checkpoint/agentic-access/checkpoint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/checkpoint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/checkpoint/security/checkpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkpoint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/checkpoint/authentication/checkpoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkpoint-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/check-point-software-technologies
- group: company
  title: ''
  type: Website
  url: https://www.checkpoint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sc1.checkpoint.com/documents/
- group: operate
  title: ''
  type: Support
  url: https://www.checkpoint.com/support-services/
- group: start
  title: ''
  type: Login
  url: https://portal.checkpoint.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.checkpoint.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/CheckPointSW
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.checkpoint.com/about-us/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.checkpoint.com/about-us/privacy-statement/
- group: design
  href: https://artifacts.apis.io/checkpoint/json-ld/checkpoint-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/checkpoint-context.jsonld
- group: docs
  href: https://artifacts.apis.io/checkpoint/json-schema/checkpoint-host-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/checkpoint-host-schema.json
- group: docs
  href: https://artifacts.apis.io/checkpoint/json-schema/checkpoint-access-rule-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/checkpoint-access-rule-schema.json
- group: design
  href: https://artifacts.apis.io/checkpoint/spectral/checkpoint-spectral.yml
  title: ''
  type: Spectral
  url: spectral/checkpoint-spectral.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.cgn.portal.checkpoint.com/llms.txt
created: '2025-01-08'
description: Check Point Software Technologies is a global cybersecurity vendor providing network, cloud, endpoint, mobile, and email security through its Quantum, CloudGuard, and Harmony product families. Check Point exposes a wide range of REST APIs for security automation, including the Smart-1 Management API, Gaia OS API, CloudGuard cloud security posture API, Identity Awareness API, Spark and Zero Touch device management APIs, Harmony Email and Collaboration API, Threat Hunting (TH) API, and CloudGuard WAF API.
finops:
- has_sources: true
  method: generated
  name: Check Point Finops
  primary_unit: ''
  service_category: Security
  slug: checkpoint-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/checkpoint.png
json_schemas:
- name: Check Point Access Rule
  property_count: 9
  slug: checkpoint-access-rule
- name: Check Point Host Object
  property_count: 7
  slug: checkpoint-host
json_structures:
- name: Check Point Structure
  property_count: 0
  slug: checkpoint-structure
jsonld:
- class_count: 0
  name: Checkpoint Context
  property_count: 6
  slug: checkpoint-context
layout: provider
modified: '2026-05-19'
name: Check Point
nav: Providers
network: true
overview: 'Check Point publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Access Rules API, Cloud Accounts API, Compliance API, and 18 more. Tagged areas include Cloud Security, Cybersecurity, Endpoint Security, Firewall, and Identity Awareness.


  The Check Point catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Check Point''s developer surface includes authentication, documentation, support, engineering blog, GitHub presence, and 16 more developer resources.'
plans:
- name: Check Point Plans Pricing
  plan_count: 1
  slug: checkpoint-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Check Point Rate Limits
  slug: checkpoint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Check Point — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: checkpoint-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.75
  coverage:
    artifact_dirs: 23
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 9.8
    contract_quality: 45.4
    developer_ergonomics: 27.9
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 30.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 66.7
      derived: 4
      marker_coverage: 23.5
      total: 17
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/checkpoint/checkpoint-2026-07-25T205134.png
security:
- kind: authentication
  name: Check Point Authentication
  slug: checkpoint-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Check Point Domain Security
  slug: checkpoint-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: checkpoint
tags:
- Cloud Security
- Cybersecurity
- Endpoint Security
- Firewall
- Identity Awareness
- Mobile Security
- Network Security
- Security
- Threat Prevention
- WAF
website: https://www.checkpoint.com/
---
