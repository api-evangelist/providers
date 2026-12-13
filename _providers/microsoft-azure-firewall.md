---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 19
  human_in_the_loop: 2
  name: Azure Firewall Agentic Access
  operation_count: 34
  slug: microsoft-azure-firewall-agentic-access
  summary_line: 34 operations · 19 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FirewallPolicies API from Azure Firewall — 3 operation(s) for firewallpolicies.
  name: Azure Firewall Firewall Policies API
  slug: microsoft-azure-firewall-firewallpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FirewallPolicyKubeSelectorGroups API from Azure Firewall — 2 operation(s) for firewallpolicykubeselectorgroups.
  name: Azure Firewall Firewall Policy Kube Selector Groups API
  slug: microsoft-azure-firewall-firewallpolicykubeselectorgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FirewallPolicyRuleCollectionGroups API from Azure Firewall — 2 operation(s) for firewallpolicyrulecollectiongroups.
  name: Azure Firewall Firewall Policy Rule Collection Groups API
  slug: microsoft-azure-firewall-firewallpolicyrulecollectiongroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Firewall — 7 operation(s) for subscriptions.
  name: Azure Firewall Subscriptions API
  slug: microsoft-azure-firewall-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Firewalls operations
  name: Azure Firewall Firewalls API
  slug: microsoft-azure-firewall-firewalls-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations operations
  name: Azure Firewall Operations API
  slug: microsoft-azure-firewall-operations-api
artifact_total: 33
collections:
- collection_type: open
  name: Azure Firewall REST Firewalls API
  slug: open-microsoft-azure-firewall-firewalls-api
- collection_type: open
  name: Azure Firewall REST Firewalls Operations API
  slug: open-microsoft-azure-firewall-operations-api
- collection_type: open
  name: Azure Firewall REST API
  slug: open-microsoft-azure-firewall
common:
- group: design
  href: https://artifacts.apis.io/microsoft-azure-firewall/rules/microsoft-azure-firewall-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-firewall-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-firewall/json-ld/microsoft-azure-firewall-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-firewall-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-firewall/vocabulary/microsoft-azure-firewall-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-firewall-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-firewall/data-model/microsoft-azure-firewall-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-firewall-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-firewall/conventions/microsoft-azure-firewall-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-firewall-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-firewall/conventions/microsoft-azure-firewall-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-firewall-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/microsoft-azure-firewall/lifecycle/microsoft-azure-firewall-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-firewall-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-firewall/errors/microsoft-azure-firewall-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-firewall-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-firewall/conformance/microsoft-azure-firewall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-firewall-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-firewall/llms/microsoft-azure-firewall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-firewall-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-firewall/well-known/microsoft-azure-firewall-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-firewall-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-firewall/well-known/microsoft-azure-firewall-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-firewall-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-firewall/hosts/microsoft-azure-firewall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-firewall-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-firewall/vendors/microsoft-azure-firewall-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-firewall-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-firewall/packages/microsoft-azure-firewall-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-firewall-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-firewall/packages/microsoft-azure-firewall-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-firewall-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/mcpp/blog/marketplace-blog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.azure.com/
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-firewall/security/microsoft-azure-firewall-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-firewall-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-firewall/security/microsoft-azure-firewall-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-firewall-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-firewall/plans/microsoft-azure-firewall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-firewall-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-firewall/rate-limits/microsoft-azure-firewall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-firewall-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-firewall/finops/microsoft-azure-firewall-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-firewall-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-firewall/capabilities/microsoft-azure-firewall-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/microsoft-azure-firewall-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-firewall/agentic-access/microsoft-azure-firewall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-firewall-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-firewall/security/microsoft-azure-firewall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-firewall-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-firewall/authentication/microsoft-azure-firewall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-firewall-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-firewall/scopes/microsoft-azure-firewall-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-firewall-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-firewall/terms/microsoft-azure-firewall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-firewall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-firewall/eligibility/microsoft-azure-firewall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-azure-firewall-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-firewall/ai-preferences/microsoft-azure-firewall-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-firewall-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-firewall/data-license/microsoft-azure-firewall-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-firewall-data-license.yml
created: '2026-03-13'
description: Azure Firewall is a managed cloud-based network security service that protects your Azure Virtual Network resources. The REST API supports configuring network rules, application rules, NAT rules, and DNS proxy settings, with built-in high availability, unrestricted cloud scalability, and threat intelligence-based filtering.
finops:
- has_sources: false
  method: generated
  name: Azure Firewall Finops
  primary_unit: request
  service_category: API
  slug: microsoft-azure-firewall-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-firewall.png
json_schemas:
- name: FirewallPolicyDraft
  property_count: 1
  slug: microsoft-azure-firewall-firewall-policy-draft
- name: FirewallPolicyKubeSelectorGroupListResult
  property_count: 2
  slug: microsoft-azure-firewall-firewall-policy-kube-selector-group-list-result
- name: FirewallPolicyKubeSelectorGroup
  property_count: 2
  slug: microsoft-azure-firewall-firewall-policy-kube-selector-group
- name: FirewallPolicyListResult
  property_count: 2
  slug: microsoft-azure-firewall-firewall-policy-list-result
- name: FirewallPolicyRuleCollectionGroupDraft
  property_count: 1
  slug: microsoft-azure-firewall-firewall-policy-rule-collection-group-draft
- name: FirewallPolicyRuleCollectionGroupListResult
  property_count: 2
  slug: microsoft-azure-firewall-firewall-policy-rule-collection-group-list-result
- name: FirewallPolicyRuleCollectionGroup
  property_count: 2
  slug: microsoft-azure-firewall-firewall-policy-rule-collection-group
- name: FirewallPolicy
  property_count: 3
  slug: microsoft-azure-firewall-firewall-policy
- name: IDPSQueryObject
  property_count: 5
  slug: microsoft-azure-firewall-idpsquery-object
- name: OperationList
  property_count: 2
  slug: microsoft-azure-firewall-operation-list
- name: QueryResults
  property_count: 2
  slug: microsoft-azure-firewall-query-results
- name: SignaturesOverridesList
  property_count: 1
  slug: microsoft-azure-firewall-signatures-overrides-list
- name: SignaturesOverrides
  property_count: 1
  slug: microsoft-azure-firewall-signatures-overrides
jsonld:
- class_count: 5
  name: Microsoft Azure Firewall Context
  property_count: 11
  slug: microsoft-azure-firewall-context
layout: provider
modified: '2026-11-12'
name: Azure Firewall
nav: Providers
network: true
overview: 'Azure Firewall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Firewall Policies API, Firewall Policy Kube Selector Groups API, Firewall Policy Rule Collection Groups API, and 3 more. Tagged areas include Cloud Security, Firewall, Network Security, and Threat Protection.


  The Azure Firewall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Firewall''s developer surface includes changelog, engineering blog, getting-started guide, documentation, authentication, developer portal, pricing, and 39 more developer resources.'
plans:
- name: Azure Firewall Plans Pricing
  plan_count: 3
  slug: microsoft-azure-firewall-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Azure Firewall Rate Limits
  slug: microsoft-azure-firewall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Azure Firewall API Rules
  rule_count: 59
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 8
  slug: microsoft-azure-firewall-rules
scopes:
- name: Azure Firewall Scopes
  scope_count: 1
  slug: microsoft-azure-firewall-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.43
  coverage:
    artifact_dirs: 35
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 55.8
    discoverability: 76.8
    operational_transparency: 50.0
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-firewall/microsoft-azure-firewall-2026-06-20T185416.png
security:
- kind: authentication
  name: Azure Firewall Authentication
  slug: microsoft-azure-firewall-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Firewall Domain Security
  slug: microsoft-azure-firewall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Firewall Vulnerability Disclosure
  slug: microsoft-azure-firewall-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Firewall Trust Center
  slug: microsoft-azure-firewall-trust-center
  summary_line: GDPR
slug: microsoft-azure-firewall
tags:
- Cloud Security
- Firewall
- Network Security
- Threat Protection
website: https://www.microsoft.com/
---
