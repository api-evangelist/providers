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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Anchore Agentic Access
  operation_count: 11
  slug: anchore-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://anchore.example.com/v2
  baseurl_source: declared
  description: The Images API from Anchore — 2 operation(s) for images.
  name: Anchore Images API
  phrasing_intents:
  - id: listImages
    intent: List analyzed images
    question: Which container images have been analyzed by Anchore Enterprise?
  - id: addImage
    intent: Submit an image for analysis
    question: How do I submit a container image for vulnerability scanning?
  - id: getImage
    intent: Get details of an analyzed image
    question: What are the details of a specific analyzed image?
  phrasing_ops: 3
  slug: anchore-images-api
- baseURL: https://anchore.example.com/v2
  baseurl_source: declared
  description: The Policies API from Anchore — 2 operation(s) for policies.
  name: Anchore Policies API
  phrasing_intents:
  - id: checkImagePolicy
    intent: Check an image against a policy
    question: Is this image digest compliant with my security policy?
  - id: listPolicies
    intent: List security policies
    question: Which security policies are configured in Anchore Enterprise?
  - id: createPolicy
    intent: Create a security policy
    question: How do I create a new security policy?
  phrasing_ops: 3
  slug: anchore-policies-api
- baseURL: https://anchore.example.com/v2
  baseurl_source: declared
  description: The Registries API from Anchore — 1 operation(s) for registries.
  name: Anchore Registries API
  phrasing_intents:
  - id: listRegistries
    intent: List configured container registries
    question: Which container registries are configured in Anchore Enterprise?
  phrasing_ops: 1
  slug: anchore-registries-api
- baseURL: https://anchore.example.com/v2
  baseurl_source: declared
  description: The SBOM API from Anchore — 1 operation(s) for sbom.
  name: Anchore SBOM API
  phrasing_intents:
  - id: getImageSbom
    intent: Get an image's Software Bill of Materials
    question: What are the components inside a container image?
  phrasing_ops: 1
  slug: anchore-sbom-api
- baseURL: https://anchore.example.com/v2
  baseurl_source: declared
  description: The Subscriptions API from Anchore — 1 operation(s) for subscriptions.
  name: Anchore Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List image event subscriptions
    question: Which image tags am I subscribed to for events?
  - id: createSubscription
    intent: Subscribe to events for an image tag
    question: How do I get notified when a specific image tag is scanned?
  phrasing_ops: 2
  slug: anchore-subscriptions-api
- baseURL: https://anchore.example.com/v2
  baseurl_source: declared
  description: The Vulnerabilities API from Anchore — 1 operation(s) for vulnerabilities.
  name: Anchore Vulnerabilities API
  phrasing_intents:
  - id: getImageVulnerabilities
    intent: Get vulnerabilities for an image
    question: What CVEs and vulnerabilities are found in a scanned image?
  phrasing_ops: 1
  slug: anchore-vulnerabilities-api
arazzos:
- description: Submit a container image for analysis, poll until analyzed, then pull its vulnerabilities and policy evaluation.
  name: Anchore Analyze Image End to End
  slug: anchore-analyze-image-workflow
- description: Create a new security policy, then immediately evaluate an analyzed image against it to observe the gate result.
  name: Anchore Create Policy and Evaluate Image
  slug: anchore-create-policy-and-evaluate-workflow
- description: Confirm an image is analyzed, then export its CycloneDX SBOM and its vulnerability report for downstream compliance use.
  name: Anchore Image SBOM and Vulnerability Pull
  slug: anchore-image-sbom-and-vulns-workflow
- description: Confirm a registry is configured, then submit an image from it for analysis and confirm the queue.
  name: Anchore Registry Image Onboarding
  slug: anchore-registry-scan-workflow
- description: Find an active analyzed image by tag, force a fresh vulnerability scan, and gate it against policy.
  name: Anchore Rescan Active Image and Gate
  slug: anchore-rescan-active-images-workflow
- description: Evaluate an analyzed image against policy and, when it fails the gate, subscribe to ongoing policy-evaluation notifications for its tag.
  name: Anchore Subscribe on Policy Failure
  slug: anchore-subscribe-on-policy-fail-workflow
artifact_total: 58
collections:
- collection_type: postman
  name: Anchore Enterprise API
  slug: postman-anchore-enterprise-api
- collection_type: open
  name: Anchore Enterprise Images API
  slug: open-anchore-images-api
- collection_type: open
  name: Anchore Enterprise Images Policies API
  slug: open-anchore-policies-api
- collection_type: open
  name: Anchore Enterprise Images Registries API
  slug: open-anchore-registries-api
- collection_type: open
  name: Anchore Enterprise Images SBOM API
  slug: open-anchore-sbom-api
- collection_type: open
  name: Anchore Enterprise Images Subscriptions API
  slug: open-anchore-subscriptions-api
- collection_type: open
  name: Anchore Enterprise Images Vulnerabilities API
  slug: open-anchore-vulnerabilities-api
common:
- group: commercial
  href: https://artifacts.apis.io/anchore/plans/anchore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anchore-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anchore/rate-limits/anchore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anchore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anchore/finops/anchore-finops.yml
  title: ''
  type: FinOps
  url: finops/anchore-finops.yml
- group: other
  href: https://artifacts.apis.io/anchore/capabilities/anchore-capability-edges.yml
  title: Anchore Business Capability Map
  type: CapabilityMap
  url: capabilities/anchore-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.anchore.com/
- group: agent
  href: https://artifacts.apis.io/anchore/agentic-access/anchore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anchore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anchore/security/anchore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anchore-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anchore/authentication/anchore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anchore-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/anchore/overview
- group: design
  href: https://artifacts.apis.io/anchore/arazzo/anchore-analyze-image-workflow.yml
  title: Anchore Analyze Image End to End
  type: Arazzo
  url: arazzo/anchore-analyze-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/anchore/arazzo/anchore-create-policy-and-evaluate-workflow.yml
  title: Anchore Create Policy and Evaluate Image
  type: Arazzo
  url: arazzo/anchore-create-policy-and-evaluate-workflow.yml
- group: design
  href: https://artifacts.apis.io/anchore/arazzo/anchore-image-sbom-and-vulns-workflow.yml
  title: Anchore Image SBOM and Vulnerability Pull
  type: Arazzo
  url: arazzo/anchore-image-sbom-and-vulns-workflow.yml
- group: design
  href: https://artifacts.apis.io/anchore/arazzo/anchore-registry-scan-workflow.yml
  title: Anchore Registry Image Onboarding
  type: Arazzo
  url: arazzo/anchore-registry-scan-workflow.yml
- group: design
  href: https://artifacts.apis.io/anchore/arazzo/anchore-rescan-active-images-workflow.yml
  title: Anchore Rescan Active Image and Gate
  type: Arazzo
  url: arazzo/anchore-rescan-active-images-workflow.yml
- group: design
  href: https://artifacts.apis.io/anchore/arazzo/anchore-subscribe-on-policy-fail-workflow.yml
  title: Anchore Subscribe on Policy Failure
  type: Arazzo
  url: arazzo/anchore-subscribe-on-policy-fail-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anchore
- group: start
  title: ''
  type: Portal
  url: https://anchore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anchore.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anchore.com/current/docs/quickstart/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.anchore.com/current/docs/using/api_usage/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anchore
- group: company
  title: ''
  type: Blog
  url: https://anchore.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://anchore.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://anchore.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.anchore.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anchore.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anchore.com/privacy-policy/
- group: docs
  href: https://artifacts.apis.io/anchore/json-schema/anchore-image-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/anchore-image-schema.json
- group: docs
  href: https://artifacts.apis.io/anchore/json-schema/anchore-vulnerability-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/anchore-vulnerability-schema.json
- group: docs
  href: https://artifacts.apis.io/anchore/json-schema/anchore-sbom-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/anchore-sbom-schema.json
- group: design
  href: https://artifacts.apis.io/anchore/rules/anchore-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/anchore-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/anchore/vocabulary/anchore-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/anchore-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/anchore/json-ld/anchore-enterprise-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anchore-enterprise-api-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://anchore.com/integrations/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/anchore/grype-mcp
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.anchore.com/llms.txt
created: '2026-03-26'
description: Anchore is a container and software supply chain security company providing open source and enterprise tools for vulnerability scanning, SBOM generation, policy enforcement, and continuous compliance. Core open source products include Syft (SBOM generator for container images and filesystems), Grype (vulnerability scanner), and Grant (license scanner). The Anchore Enterprise platform adds policy engines, CI/CD integrations, registry connectors, Kubernetes admission control, and reporting. Anchore supports CycloneDX and SPDX SBOM formats and integrates with Docker, Kubernetes, GitHub Actions, Jenkins, and major cloud registries.
features:
- Container image vulnerability scanning (OS and language packages)
- SBOM generation in CycloneDX and SPDX formats (Syft)
- Policy-based compliance enforcement
- Kubernetes admission controller integration
- CI/CD pipeline integration (GitHub Actions, Jenkins, GitLab)
- Registry connectors (Docker Hub, ECR, GCR, ACR, Harbor)
- License scanning and compliance (Grant)
- Grype vulnerability database with NVD, GitHub Advisory, and custom feeds
- Anchore Enterprise reporting and audit logging
- REST API for image analysis, subscriptions, and notifications
finops:
- has_sources: false
  method: generated
  name: Anchore Finops
  primary_unit: request
  service_category: API
  slug: anchore-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anchore.png
integrations:
- GitHub Actions (syft-action, scan-action)
- Kubernetes (anchore-charts, admission controller)
- Docker and OCI registries
- Jenkins pipeline integration
- Harbor registry integration
- Amazon ECR, Google GCR, Azure ACR
- Grype vulnerability database
- CycloneDX and SPDX SBOM standards
json_schemas:
- name: Anchore Image
  property_count: 6
  slug: anchore-image
- name: Anchore SBOM
  property_count: 5
  slug: anchore-sbom
- name: Anchore Vulnerability
  property_count: 9
  slug: anchore-vulnerability
json_structures:
- name: Anchore Image Structure
  property_count: 0
  slug: anchore-image-structure
jsonld:
- class_count: 0
  name: Anchore Enterprise Api Context
  property_count: 14
  slug: anchore-enterprise-api-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Anchore
nav: Providers
network: true
overview: 'Anchore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Images API, Policies API, Registries API, and 3 more. Tagged areas include Container Security, Containers, SBOM, Software Supply Chain, and Vulnerability Scanning.


  The Anchore catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Anchore''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, support, pricing, and 29 more developer resources.'
plans:
- name: Anchore Plans Pricing
  plan_count: 3
  slug: anchore-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Anchore Rate Limits
  slug: anchore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Anchore — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: anchore-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Anchore API Rules
  rule_count: 19
  severity_counts:
    error: 5
    hint: 1
    info: 1
    warn: 12
  slug: anchore-spectral-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.68
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 64.6
    developer_ergonomics: 33.7
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anchore/anchore-2026-07-25T200203.png
security:
- kind: authentication
  name: Anchore Authentication
  slug: anchore-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Anchore Domain Security
  slug: anchore-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: anchore
tags:
- Container Security
- Containers
- SBOM
- Software Supply Chain
- Vulnerability Scanning
use_cases:
- Shift-left container security scanning in CI/CD pipelines
- Generate SBOMs for software supply chain transparency
- Enforce image policies at Kubernetes admission control
- Track vulnerabilities across container registries and deployed images
- License compliance scanning for open source components
- Continuous compliance monitoring for regulated industries
- Developer self-service security scanning via CLI tools
website: https://www.anchore.com/
---
