---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Google Cloud Armor Agentic Access
  operation_count: 7
  slug: google-cloud-armor-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 1
apis:
- baseURL: https://compute.googleapis.com/compute/v1
  baseurl_source: declared
  description: Manage individual rules within security policies
  name: Google Cloud Armor SecurityPolicyRules API
  phrasing_intents:
  - id: addSecurityPolicyRule
    intent: Add a rule to a security policy
    question: How do I add a new rule to a Google Cloud Armor security policy?
  - id: removeSecurityPolicyRule
    intent: Remove a rule from a security policy
    question: How do I delete a rule from a Google Cloud Armor security policy?
  phrasing_ops: 2
  slug: google-cloud-armor-securitypolicyrules-api
- baseURL: https://compute.googleapis.com/compute/v1
  baseurl_source: declared
  description: Manage security policies for Cloud Armor
  name: Google Cloud Armor Security Policies API
  phrasing_intents:
  - id: listSecurityPolicies
    intent: List Cloud Armor security policies
    question: Which security policies protect my project's web traffic?
  - id: createSecurityPolicy
    intent: Create a Cloud Armor security policy
    question: How do I create a new security policy to protect my web app?
  - id: getSecurityPolicy
    intent: Get a Cloud Armor security policy
    question: What rules are in a particular security policy?
  - id: patchSecurityPolicy
    intent: Update a Cloud Armor security policy
    question: Can I change the rules in an existing security policy?
  - id: deleteSecurityPolicy
    intent: Delete a Cloud Armor security policy
    question: How do I remove a security policy from my project?
  phrasing_ops: 5
  slug: google-cloud-armor-security-policies-api
artifact_total: 19
collections:
- collection_type: postman
  name: Google Cloud Armor SecurityPolicies API
  slug: postman-google-cloud-armor-securitypolicies-api
- collection_type: postman
  name: Google Cloud Armor SecurityPolicies SecurityPolicyRules API
  slug: postman-google-cloud-armor-securitypolicyrules-api
- collection_type: open
  name: Google Cloud Armor SecurityPolicies API
  slug: open-google-cloud-armor-securitypolicies-api
- collection_type: open
  name: Google Cloud Armor SecurityPolicies SecurityPolicyRules API
  slug: open-google-cloud-armor-securitypolicyrules-api
- collection_type: open
  name: Google Cloud Armor API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-armor/rules/google-cloud-armor-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-armor-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-armor/rules/google-cloud-armor-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-armor-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-armor/json-ld/google-cloud-armor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-armor-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-armor/vocabulary/google-cloud-armor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-armor-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-armor/data-model/google-cloud-armor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-armor-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-armor/cli/google-cloud-armor-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-armor-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-armor/changelog/google-cloud-armor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-armor-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-armor/conventions/google-cloud-armor-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-armor-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-armor/conventions/google-cloud-armor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-armor-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-armor/conformance/google-cloud-armor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-armor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-armor/llms/google-cloud-armor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-armor-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-armor/mcp/google-cloud-armor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-armor-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-armor/well-known/google-cloud-armor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-armor-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-armor/well-known/google-cloud-armor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-armor-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-armor/hosts/google-cloud-armor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-armor-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-armor/packages/google-cloud-armor-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-armor-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-armor/packages/google-cloud-armor-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-armor-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S100736443:1794446608374802
- group: commercial
  href: https://artifacts.apis.io/google-cloud-armor/plans/google-cloud-armor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-armor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-armor/rate-limits/google-cloud-armor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-armor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-armor/finops/google-cloud-armor-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-armor-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-armor/capabilities/google-cloud-armor-capability-edges.yml
  title: Google Cloud Armor Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-armor-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-armor/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-armor/agentic-access/google-cloud-armor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-armor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-armor/security/google-cloud-armor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-armor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-armor/security/google-cloud-armor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-armor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-armor/authentication/google-cloud-armor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-armor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-armor/scopes/google-cloud-armor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-armor-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/armor
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/armor/docs/configure-security-policies
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/armor/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/armor/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/armor/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-armor/json-ld/json-ld.yml
  title: ''
  type: JSONLDContext
  url: json-ld/json-ld.yml
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/cloud-armor-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-armor/terms/google-cloud-armor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-armor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-armor/eligibility/google-cloud-armor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-armor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-armor/ai-preferences/google-cloud-armor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-armor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-armor/data-license/google-cloud-armor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-armor-data-license.yml
created: '2026-03-13'
description: Google Cloud Armor provides DDoS protection and web application firewall (WAF) capabilities for Google Cloud applications, enabling you to create security policies that protect your services from attacks and unwanted traffic.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Armor Finops
  primary_unit: hour
  service_category: ''
  slug: google-cloud-armor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-armor.png
jsonld:
- class_count: 4
  name: Google Cloud Armor Context
  property_count: 13
  slug: google-cloud-armor-context
layout: provider
mcp_servers:
- description: Remote MCP server at compute.googleapis.com requiring OAuth; 29 tools listed.
  name: Google Cloud Armor MCP
  slug: google-cloud-armor-mcp
modified: '2026-05-19'
name: Google Cloud Armor
nav: Providers
network: true
overview: 'Google Cloud Armor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: SecurityPolicyRules API and Security Policies API. Tagged areas include DDoS Protection, Firewall, Google Cloud, Security, and WAF.


  The Google Cloud Armor catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Armor''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 41 more developer resources.'
plans:
- name: Google Cloud Armor Plans Pricing
  plan_count: 9
  slug: google-cloud-armor-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 14
  name: Google Cloud Armor Rate Limits
  slug: google-cloud-armor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Armor — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-armor-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Google Cloud Armor API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-armor-rules
scopes:
- name: Google Cloud Armor Scopes
  scope_count: 2
  slug: google-cloud-armor-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.37
  coverage:
    artifact_dirs: 41
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 73.3
    discoverability: 85.0
    operational_transparency: 71.4
  previous_composite: 70.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-armor/google-cloud-armor-2026-06-20T182043.png
security:
- kind: authentication
  name: Google Cloud Armor Authentication
  slug: google-cloud-armor-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Armor Domain Security
  slug: google-cloud-armor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Armor Vulnerability Disclosure
  slug: google-cloud-armor-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-armor
tags:
- DDoS Protection
- Firewall
- Google Cloud
- Security
- WAF
website: https://www.google.com/
---
