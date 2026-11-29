---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 69
  human_in_the_loop: 0
  name: Virtru Agentic Access
  operation_count: 116
  slug: virtru-agentic-access
  summary_line: 116 operations · 69 acting
api_count: 15
apis:
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: The authorization.AuthorizationService API from Virtru — 3 operation(s) for authorization.authorizationservice.
  name: Virtru authorization.AuthorizationService API
  slug: virtru-authorization-authorizationservice-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: The authorization.v2.AuthorizationService API from Virtru — 4 operation(s) for authorization.v2.authorizationservice.
  name: Virtru authorization.v2.AuthorizationService API
  slug: virtru-authorization-v2-authorizationservice-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: The entityresolution.v2.EntityResolutionService API from Virtru — 2 operation(s) for entityresolution.v2.entityresolutionservice.
  name: Virtru Entityresolution.v2.Entity Resolution Service API
  slug: virtru-entityresolution-v2-entityresolutionservice-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: Get app info from the root path
  name: Virtru Kas.Access Service API
  slug: virtru-kas-accessservice-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: The policy.actions.ActionService API from Virtru — 5 operation(s) for policy.actions.actionservice.
  name: Virtru Policy.actions.Action Service API
  slug: virtru-policy-actions-actionservice-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: / / Attribute Service /
  name: Virtru Policy.attributes.Attributes Service API
  slug: virtru-policy-attributes-attributesservice-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: The policy.kasregistry.KeyAccessServerRegistryService API from Virtru — 14 operation(s) for policy.kasregistry.keyaccessserverregistryservice.
  name: Virtru Policy.kasregistry.Key Access Server Registry Service API
  slug: virtru-policy-kasregistry-keyaccessserverregistryservice-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: The policy.keymanagement.KeyManagementService API from Virtru — 5 operation(s) for policy.keymanagement.keymanagementservice.
  name: Virtru Policy.keymanagement.Key Management Service API
  slug: virtru-policy-keymanagement-keymanagementservice-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: The policy.namespaces.NamespaceService API from Virtru — 9 operation(s) for policy.namespaces.namespaceservice.
  name: Virtru Policy.namespaces.Namespace Service API
  slug: virtru-policy-namespaces-namespaceservice-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: / / Obligation Service /
  name: Virtru Policy.obligations.Service API
  slug: virtru-policy-obligations-service-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: Registered Resources
  name: Virtru Policy.registeredresources.Registered Resources Service API
  slug: virtru-policy-registeredresources-registeredresourcesservice-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: Resource Mapping Groups
  name: Virtru Policy.resourcemapping.Resource Mapping Service API
  slug: virtru-policy-resourcemapping-resourcemappingservice-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: The policy.subjectmapping.SubjectMappingService API from Virtru — 12 operation(s) for policy.subjectmapping.subjectmappingservice.
  name: Virtru Policy.subjectmapping.Subject Mapping Service API
  slug: virtru-policy-subjectmapping-subjectmappingservice-api
- baseURL: https://api.virtru.com
  baseurl_source: declared
  description: The wellknownconfiguration.WellKnownService API from Virtru — 1 operation(s) for wellknownconfiguration.wellknownservice.
  name: Virtru Wellknownconfiguration.Well Known Service API
  slug: virtru-wellknownconfiguration-wellknownservice-api
artifact_total: 39
collections:
- collection_type: open
  name: authorization authorization.AuthorizationService API
  slug: open-virtru-authorization-authorizationservice-api
- collection_type: open
  name: authorization authorization.AuthorizationService authorization.v2.AuthorizationService API
  slug: open-virtru-authorization-v2-authorizationservice-api
- collection_type: open
  name: authorization authorization.AuthorizationService entityresolution.v2.EntityResolutionService API
  slug: open-virtru-entityresolution-v2-entityresolutionservice-api
- collection_type: open
  name: authorization authorization.AuthorizationService kas.AccessService API
  slug: open-virtru-kas-accessservice-api
- collection_type: open
  name: authorization authorization.AuthorizationService policy.actions.ActionService API
  slug: open-virtru-policy-actions-actionservice-api
- collection_type: open
  name: authorization authorization.AuthorizationService policy.attributes.AttributesService API
  slug: open-virtru-policy-attributes-attributesservice-api
- collection_type: open
  name: authorization authorization.AuthorizationService policy.kasregistry.KeyAccessServerRegistryService API
  slug: open-virtru-policy-kasregistry-keyaccessserverregistryservice-api
- collection_type: open
  name: authorization authorization.AuthorizationService policy.keymanagement.KeyManagementService API
  slug: open-virtru-policy-keymanagement-keymanagementservice-api
- collection_type: open
  name: authorization authorization.AuthorizationService policy.namespaces.NamespaceService API
  slug: open-virtru-policy-namespaces-namespaceservice-api
- collection_type: open
  name: authorization authorization.AuthorizationService policy.obligations.Service API
  slug: open-virtru-policy-obligations-service-api
- collection_type: open
  name: authorization authorization.AuthorizationService policy.registeredresources.RegisteredResourcesService API
  slug: open-virtru-policy-registeredresources-registeredresourcesservice-api
- collection_type: open
  name: authorization authorization.AuthorizationService policy.resourcemapping.ResourceMappingService API
  slug: open-virtru-policy-resourcemapping-resourcemappingservice-api
- collection_type: open
  name: authorization authorization.AuthorizationService policy.subjectmapping.SubjectMappingService API
  slug: open-virtru-policy-subjectmapping-subjectmappingservice-api
- collection_type: open
  name: authorization authorization.AuthorizationService wellknownconfiguration.WellKnownService API
  slug: open-virtru-wellknownconfiguration-wellknownservice-api
common:
- group: commercial
  href: https://artifacts.apis.io/virtru/plans/virtru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/virtru-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.virtru.com/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://www.virtru.com/newsroom/rss.xml
- group: other
  href: https://artifacts.apis.io/virtru/capabilities/virtru-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/virtru-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.virtru.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.virtru.com/developers/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://opentdf.io
- group: docs
  title: ''
  type: APIReference
  url: https://opentdf.io/OpenAPI-clients
- group: start
  title: ''
  type: GettingStarted
  url: https://opentdf.io/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opentdf
- group: company
  title: ''
  type: Blog
  url: https://www.virtru.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.virtru.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virtru.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.virtru.com/terms-of-service
- group: build
  href: https://artifacts.apis.io/virtru/packages/virtru-packages.yml
  title: ''
  type: Packages
  url: packages/virtru-packages.yml
- group: build
  href: https://artifacts.apis.io/virtru/packages/virtru-packages.yml
  title: ''
  type: SDKs
  url: packages/virtru-packages.yml
- group: build
  href: https://artifacts.apis.io/virtru/cli/virtru-cli.yml
  title: ''
  type: CLI
  url: cli/virtru-cli.yml
- group: auth
  href: https://artifacts.apis.io/virtru/authentication/virtru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/virtru-authentication.yml
- group: design
  href: https://artifacts.apis.io/virtru/conventions/virtru-conventions.yml
  title: ''
  type: Conventions
  url: conventions/virtru-conventions.yml
- group: design
  href: https://artifacts.apis.io/virtru/errors/virtru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/virtru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/virtru/lifecycle/virtru-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/virtru-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/virtru/lifecycle/virtru-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/virtru-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/virtru/changelog/virtru-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/virtru-changelog.yml
- group: design
  href: https://artifacts.apis.io/virtru/data-model/virtru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/virtru-data-model.yml
- group: design
  href: https://artifacts.apis.io/virtru/conformance/virtru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/virtru-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.virtru.com/
- group: other
  href: https://artifacts.apis.io/virtru/grpc/virtru-kas.proto
  title: ''
  type: Protobuf
  url: grpc/virtru-kas.proto
- group: agent
  href: https://artifacts.apis.io/virtru/mcp/virtru-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/virtru-mcp.yml
- group: agent
  href: https://artifacts.apis.io/virtru/llms/virtru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virtru-llms.txt
- group: agent
  href: https://artifacts.apis.io/virtru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/virtru/overlays/virtru-kas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/virtru-kas-overlay.yaml
- group: other
  href: https://artifacts.apis.io/virtru/overlays/virtru-policy-attributes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/virtru-policy-attributes-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/virtru/well-known/virtru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/virtru-well-known.yml
- group: agent
  href: https://artifacts.apis.io/virtru/agentic-access/virtru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/virtru-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/virtru/security/virtru-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/virtru-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/virtru/security/virtru-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/virtru-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.virtru.com/responsible-disclosure/
- group: auth
  href: https://artifacts.apis.io/virtru/security/virtru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virtru-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/virtru/terms/virtru-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/virtru-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/virtru/privacy/virtru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/virtru-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/virtru/compliance/virtru-compliance.yml
  title: ''
  type: Attestations
  url: compliance/virtru-compliance.yml
- group: other
  href: https://artifacts.apis.io/virtru/eligibility/virtru-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/virtru-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/virtru/ai-preferences/virtru-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/virtru-ai-preferences.yml
created: '2026-07-17'
description: Virtru is a data-centric security company whose Data Security Platform is built on OpenTDF, the open Trusted Data Format. Applications encrypt data with attribute-based access control (ABAC) and enforce who can decrypt it through Key Access Servers (KAS), independent of where the data travels — email, files, SaaS, and data pipelines. The platform exposes Connect-protocol (gRPC + HTTP/JSON) services for policy (namespaces, attributes, values, subject mappings), key access, authorization decisions, and entity resolution, authenticated with OIDC/OAuth 2.0. Virtru maintains the open-source OpenTDF project and ships SDKs for JavaScript, Go, and Java plus the otdfctl CLI. Backed by Bessemer Venture Partners and ICONIQ Capital.
finops:
- has_sources: true
  method: derived
  name: Virtru Finops
  primary_unit: package (includes 5 users)
  service_category: ''
  slug: virtru-finops
  template: false
image: https://www.virtru.com/hubfs/assets/images/logos/virtru/logomark/blue/virtru_LOGOMARKMASTER_BLUE_FINAL.png
layout: provider
modified: '2026-10-06'
name: Virtru
nav: Providers
network: true
overview: 'Virtru publishes 15 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including authorization.AuthorizationService API, authorization.v2.AuthorizationService API, Entityresolution.v2.Entity Resolution Service API, and 11 more. Tagged areas include Company, Cybersecurity, Data Security, Encryption, and Access Control.


  The Virtru catalog on APIs.io includes 1 Spectral governance ruleset.


  Virtru''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, CLI, authentication, and 36 more developer resources.'
plans:
- name: Virtru Plans Pricing
  plan_count: 4
  slug: virtru-plans-pricing
- name: Virtru Price Estimates
  plan_count: 0
  slug: virtru-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Virtru API Rules
  rule_count: 38
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 5
  slug: virtru-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.61
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 43.3
    developer_ergonomics: 68.5
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 60.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/virtru/virtru-2026-08-17T082758.png
security:
- kind: authentication
  name: Virtru Authentication
  slug: virtru-authentication
  summary_line: oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Virtru Domain Security
  slug: virtru-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Virtru Vulnerability Disclosure
  slug: virtru-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Virtru Trust Center
  slug: virtru-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, FedRAMP, FIPS 140
skill_count: 2
skills:
- name: Author an attribute-based access policy
  slug: virtru-author-attribute-policy
- name: Check an access decision and rewrap a key
  slug: virtru-check-access-decision
slug: virtru
tags:
- Company
- Cybersecurity
- Data Security
- Encryption
- Access Control
- Zero Trust
- Privacy
- OpenTDF
- Key Management
website: https://www.virtru.com/
---
