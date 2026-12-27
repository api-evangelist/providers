---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: NIST Special Publication 800-207 defines zero trust architecture (ZTA) and provides a roadmap for organizations migrating to ZTA. It describes seven ZTA tenets, three logical components (Policy Decisi
  name: NIST SP 800-207 Zero Trust Architecture
  slug: nist-sp-800-207
- description: NIST SP 800-207A extends the original ZTA guidance to cover cloud-native applications in multi-cloud environments. It addresses service mesh architectures, workload identity, microsegmentation, and AP
  name: NIST SP 800-207A ZTA for Cloud-Native Applications
  slug: nist-sp-800-207a
- description: SPIFFE is a CNCF-graduated open standard for workload identity in dynamic environments. It provides a framework for workloads to authenticate to each other using short-lived cryptographic SVIDs (SPIFF
  name: SPIFFE - Secure Production Identity Framework for Everyone
  slug: spiffe
- description: 'SPIRE is the reference implementation of SPIFFE, a CNCF-graduated production-ready toolchain for establishing trust between workloads. It issues SVIDs to workloads and exposes the SPIFFE Workload API '
  name: SPIRE - SPIFFE Runtime Environment
  slug: spire
- description: Open Policy Agent is a CNCF-graduated open source general-purpose policy engine that enables unified, context-aware policy enforcement across APIs, microservices, Kubernetes, and CI/CD pipelines. In Z
  name: Open Policy Agent (OPA)
  slug: open-policy-agent
artifact_total: 47
common:
- group: commercial
  href: https://artifacts.apis.io/zero-trust-architecture/plans/zero-trust-architecture-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zero-trust-architecture-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zero-trust-architecture/rate-limits/zero-trust-architecture-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zero-trust-architecture-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zero-trust-architecture/finops/zero-trust-architecture-finops.yml
  title: ''
  type: FinOps
  url: finops/zero-trust-architecture-finops.yml
- group: auth
  href: https://artifacts.apis.io/zero-trust-architecture/security/zero-trust-architecture-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zero-trust-architecture-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zero-trust-architecture/security/zero-trust-architecture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zero-trust-architecture-domain-security.yml
- group: start
  title: NIST Zero Trust Architecture
  type: Portal
  url: https://www.nist.gov/publications/zero-trust-architecture
- group: docs
  title: NIST SP 800-207 PDF
  type: Documentation
  url: https://nvlpubs.nist.gov/nistpubs/specialpublications/NIST.SP.800-207.pdf
- group: docs
  title: NIST SP 800-207A PDF
  type: Documentation
  url: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207A.pdf
- group: auth
  title: CISA Zero Trust Maturity Model
  type: Compliance
  url: https://www.cisa.gov/zero-trust-maturity-model
- group: auth
  title: NSA Zero Trust Guidance
  type: Compliance
  url: https://www.nsa.gov/Press-Room/News-Highlights/Article/Article/2899282/nsa-releases-guidance-on-zero-trust-security-model/
- group: auth
  title: DoD Zero Trust Reference Architecture
  type: Compliance
  url: https://dodcio.defense.gov/Portals/0/Documents/Library/ZT-Reference-Architecture.pdf
- group: start
  title: SPIFFE Project
  type: Portal
  url: https://spiffe.io/
- group: start
  title: Open Policy Agent
  type: Portal
  url: https://www.openpolicyagent.org/
- group: build
  title: SPIFFE GitHub
  type: GitHubOrganization
  url: https://github.com/spiffe
- group: build
  title: Open Policy Agent GitHub
  type: GitHubOrganization
  url: https://github.com/open-policy-agent
- group: docs
  href: https://artifacts.apis.io/zero-trust-architecture/json-schema/zero-trust-architecture-policy-schema.json
  title: Zero Trust Policy Schema
  type: JSONSchema
  url: json-schema/zero-trust-architecture-policy-schema.json
- group: docs
  href: https://artifacts.apis.io/zero-trust-architecture/json-schema/zero-trust-architecture-identity-schema.json
  title: Zero Trust Identity Schema
  type: JSONSchema
  url: json-schema/zero-trust-architecture-identity-schema.json
- group: docs
  href: https://artifacts.apis.io/zero-trust-architecture/json-schema/zero-trust-architecture-resource-schema.json
  title: Zero Trust Resource Schema
  type: JSONSchema
  url: json-schema/zero-trust-architecture-resource-schema.json
- group: design
  href: https://artifacts.apis.io/zero-trust-architecture/json-ld/zero-trust-architecture-context.jsonld
  title: Zero Trust Architecture JSON-LD Context
  type: JSONLD
  url: json-ld/zero-trust-architecture-context.jsonld
- group: design
  href: https://artifacts.apis.io/zero-trust-architecture/json-structure/zero-trust-architecture-policy-structure.json
  title: Zero Trust Policy Structure
  type: JSONStructure
  url: json-structure/zero-trust-architecture-policy-structure.json
- group: design
  href: https://artifacts.apis.io/zero-trust-architecture/json-structure/zero-trust-architecture-identity-structure.json
  title: Zero Trust Identity Structure
  type: JSONStructure
  url: json-structure/zero-trust-architecture-identity-structure.json
- group: other
  href: https://artifacts.apis.io/zero-trust-architecture/vocabulary/zero-trust-architecture-vocabulary.yaml
  title: Zero Trust Architecture Vocabulary
  type: Resources
  url: vocabulary/zero-trust-architecture-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/zero-trust-architecture/examples/zero-trust-architecture-policy-example.json
  title: Zero Trust Policy Example
  type: CodeExamples
  url: examples/zero-trust-architecture-policy-example.json
- group: build
  href: https://artifacts.apis.io/zero-trust-architecture/examples/zero-trust-architecture-identity-example.json
  title: Zero Trust Identity Example
  type: CodeExamples
  url: examples/zero-trust-architecture-identity-example.json
created: '2025'
description: Zero Trust Architecture (ZTA) is a security framework defined by NIST SP 800-207 that requires all users and devices to be authenticated, authorized, and continuously validated before being granted access to applications and data, regardless of whether they are inside or outside the network perimeter. The architecture is built on the principle of "never trust, always verify," replacing implicit trust with explicit verification for every access request. ZTA leverages APIs, identity providers, policy engines, and continuous monitoring to enforce least-privilege access across enterprise resources.
examples:
- key_count: 13
  name: Zero Trust Architecture Identity Example
  slug: zero-trust-architecture-identity-example
- key_count: 12
  name: Zero Trust Architecture Policy Example
  slug: zero-trust-architecture-policy-example
features:
- description: Every access request requires verification of user and device identity regardless of network location.
  name: Identity Verification
- description: Access is granted with minimum required permissions on a per-session basis.
  name: Least Privilege Access
- description: Networks are divided into small zones to limit lateral movement after breach.
  name: Microsegmentation
- description: All network traffic, user behavior, and device health are continuously monitored and analyzed.
  name: Continuous Monitoring
- description: Centralized policy engine evaluates access requests against defined policies.
  name: Policy Decision Point
- description: Gateway or proxy that enforces access decisions made by the policy engine.
  name: Policy Enforcement Point
- description: Cryptographic identity for workloads and services replacing static credentials.
  name: Workload Identity
- description: Device posture and compliance are verified before granting access.
  name: Device Health Attestation
- description: No user, device, or network is trusted implicitly, even inside the corporate perimeter.
  name: Implicit Trust Elimination
- description: Strong MFA is required as part of identity verification for all access.
  name: Multi-Factor Authentication
finops:
- has_sources: false
  method: generated
  name: Zero Trust Architecture Finops
  primary_unit: request
  service_category: API
  slug: zero-trust-architecture-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zero-trust-architecture.png
integrations:
- description: Workload identity standard providing SVIDs for mutual TLS authentication.
  name: SPIFFE/SPIRE
- description: Policy engine serving as the Policy Decision Point in ZTA implementations.
  name: Open Policy Agent
- description: Service mesh proxy enforcing mTLS and authorization policies as PEP.
  name: Envoy Proxy
- description: Kubernetes service mesh providing ZTA controls through SPIFFE and OPA integration.
  name: Istio
- description: Secrets management platform providing dynamic credentials in ZTA pipelines.
  name: HashiCorp Vault
- description: Identity provider for user and device authentication in ZTA implementations.
  name: Okta
- description: Cloud identity platform used as Identity Provider in enterprise ZTA deployments.
  name: Microsoft Entra ID
- description: Google's ZTA implementation providing context-aware access for enterprise applications.
  name: BeyondCorp Enterprise
- description: Zero Trust Network Access and secure web gateway platform.
  name: Cloudflare Zero Trust
- description: Cloud-native ZTNA solution providing ZTA-compliant access to private applications.
  name: Zscaler Private Access
json_schemas:
- name: Zero Trust Identity
  property_count: 15
  slug: zero-trust-architecture-identity
- name: Zero Trust Access Policy
  property_count: 12
  slug: zero-trust-architecture-policy
- name: Zero Trust Resource
  property_count: 15
  slug: zero-trust-architecture-resource
json_structures:
- name: Zero Trust Architecture Identity Structure
  property_count: 0
  slug: zero-trust-architecture-identity-structure
- name: Zero Trust Architecture Policy Structure
  property_count: 0
  slug: zero-trust-architecture-policy-structure
jsonld:
- class_count: 0
  name: Zero Trust Architecture Context
  property_count: 45
  slug: zero-trust-architecture-context
layout: provider
modified: '2026-05-03'
name: Zero Trust Architecture
nav: Providers
network: true
overview: 'Zero Trust Architecture is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Access Control, Authentication, Authorization, Cybersecurity, and Identity and Access Management.


  The Zero Trust Architecture catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zero Trust Architecture''s developer surface includes developer portal, documentation, code examples, and 21 more developer resources.'
plans:
- name: Zero Trust Architecture Plans Pricing
  plan_count: 3
  slug: zero-trust-architecture-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Zero Trust Architecture Rate Limits
  slug: zero-trust-architecture-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zero Trust Architecture — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: zero-trust-architecture-jsonschema-spectral-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 21.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 20.5
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 21.4
  previous_composite: 23.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zero-trust-architecture/zero-trust-architecture-2026-06-20T201825.png
security:
- kind: domain-security
  name: Zero Trust Architecture Domain Security
  slug: zero-trust-architecture-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Zero Trust Architecture Vulnerability Disclosure
  slug: zero-trust-architecture-vulnerability-disclosure
  summary_line: no policy recorded
slug: zero-trust-architecture
tags:
- Access Control
- Authentication
- Authorization
- Cybersecurity
- Identity and Access Management
- Least Privilege
- Network Security
- NIST
- Security
- Zero Trust
use_cases:
- description: Providing secure access to enterprise resources for remote employees without VPN.
  name: Remote Workforce Security
- description: Controlling access to multi-cloud and SaaS applications with consistent policies.
  name: Cloud Application Access
- description: Enforcing zero trust principles at API gateways with per-request authentication and authorization.
  name: API Security
- description: Using SPIFFE/SPIRE to assign cryptographic identities to Kubernetes pods.
  name: Kubernetes Workload Identity
- description: Verifying identity and integrity of software components and build pipelines.
  name: Supply Chain Security
- description: Meeting CISA Zero Trust Maturity Model requirements for federal agencies.
  name: Government Compliance
- description: Limiting damage from insider threats through continuous monitoring and least privilege.
  name: Insider Threat Mitigation
- description: Applying consistent zero trust policies across AWS, Azure, GCP, and private clouds.
  name: Multi-Cloud Security
website: https://www.nist.gov/publications/zero-trust-architecture
---
