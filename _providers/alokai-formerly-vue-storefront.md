---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The cdn API from Alokai (formerly Vue Storefront) — 2 operation(s) for cdn.
  name: Alokai (formerly Vue Storefront) cdn API
  phrasing_intents:
  - id: deleteCdnCacheByInstanceHostByHostPathByPath
    intent: Invalidate a cached URI on a domain
    question: How do I flush the CDN cache for a specific path on a domain?
  - id: deleteCdnCacheByInstancePathByPath
    intent: Invalidate a cached URI on an instance
    question: How do I purge a cached path from the CDN on a project instance?
  phrasing_ops: 2
  slug: alokai-formerly-vue-storefront-cdn-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The deploy_check API from Alokai (formerly Vue Storefront) — 1 operation(s) for deploy_check.
  name: Alokai (formerly Vue Storefront) deploy_check API
  phrasing_intents:
  - id: getDeployCheckByProjectByTag
    intent: Check whether a tag is deployed
    question: Is a given Docker tag deployed and ready?
  phrasing_ops: 1
  slug: alokai-formerly-vue-storefront-deploy-check-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The flush_cache API from Alokai (formerly Vue Storefront) — 1 operation(s) for flush_cache.
  name: Alokai (formerly Vue Storefront) Flush Cache API
  phrasing_intents:
  - id: deleteFlushCacheByProject
    intent: Flush the backend cache for an instance
    question: How do I clear the backend cache for my instance?
  phrasing_ops: 1
  slug: alokai-formerly-vue-storefront-flush-cache-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The Healthz API from Alokai (formerly Vue Storefront) — 1 operation(s) for healthz.
  name: Alokai (formerly Vue Storefront) Healthz API
  phrasing_intents:
  - id: getHealthz
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: alokai-formerly-vue-storefront-healthz-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The Instance API from Alokai (formerly Vue Storefront) — 1 operation(s) for instance.
  name: Alokai (formerly Vue Storefront) Instance API
  phrasing_intents:
  - id: getInstanceByNamespace
    intent: Get a storefront instance by namespace
    question: How do I look up a storefront instance using its namespace?
  phrasing_ops: 1
  slug: alokai-formerly-vue-storefront-instance-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The instance/{namespace} API from Alokai (formerly Vue Storefront) — 1 operation(s) for instance/{namespace}.
  name: Alokai (formerly Vue Storefront) Instance/{namespace} API
  phrasing_intents:
  - id: deleteInstanceByNamespace
    intent: Delete a developer instance
    question: How do I tear down a developer instance from Firestore?
  - id: patchInstanceByNamespace
    intent: Update an instance's configuration
    question: How do I change the API version or region of an instance?
  phrasing_ops: 2
  slug: alokai-formerly-vue-storefront-instance-namespace-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The instance/{namespace}/exists API from Alokai (formerly Vue Storefront) — 1 operation(s) for instance/{namespace}/exists.
  name: Alokai (formerly Vue Storefront) Instance/{namespace}/exists API
  phrasing_intents:
  - id: getInstanceByNamespaceExists
    intent: Check whether a namespace exists
    question: Does a namespace already exist in the instance?
  phrasing_ops: 1
  slug: alokai-formerly-vue-storefront-instance-namespace-exists-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The instance/{namespace}/ingresses API from Alokai (formerly Vue Storefront) — 2 operation(s) for instance/{namespace}/ingresses.
  name: Alokai (formerly Vue Storefront) Instance/{namespace}/ingresses API
  phrasing_intents:
  - id: getInstanceByNamespaceIngresses
    intent: List ingresses in a namespace
    question: Which ingress resources exist in a namespace and what type are they?
  - id: getV22InstanceByNamespaceIngresses
    intent: List ingresses via v2.2
    question: Can I list ingresses using the v2.2 API version?
  phrasing_ops: 2
  slug: alokai-formerly-vue-storefront-instance-namespace-ingresses-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The instance/{namespace}/kube_config API from Alokai (formerly Vue Storefront) — 2 operation(s) for instance/{namespace}/kube_config.
  name: Alokai (formerly Vue Storefront) Instance/{namespace}/kube Config API
  phrasing_intents:
  - id: getInstanceByNamespaceKubeConfig
    intent: Get the kube config for a namespace
    question: How do I download the kube config file for a namespace?
  - id: getV22InstanceByNamespaceKubeConfig
    intent: Get the v2.2 kube config for a namespace
    question: Can I fetch the v2.2 kube config for a namespace?
  phrasing_ops: 2
  slug: alokai-formerly-vue-storefront-instance-namespace-kube-config-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The instance/{namespace}/pod API from Alokai (formerly Vue Storefront) — 1 operation(s) for instance/{namespace}/pod.
  name: Alokai (formerly Vue Storefront) Instance/{namespace}/pod API
  phrasing_intents:
  - id: getInstanceByNamespacePod
    intent: List the pods of a Storefront Cloud instance
    question: Which pods are running on my Storefront Cloud instance?
  phrasing_ops: 1
  slug: alokai-formerly-vue-storefront-instance-namespace-pod-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The instance/{namespace}/pod/{pod} API from Alokai (formerly Vue Storefront) — 1 operation(s) for instance/{namespace}/pod/{pod}.
  name: Alokai (formerly Vue Storefront) Instance/{namespace}/pod/{pod} API
  phrasing_intents:
  - id: getInstanceByNamespacePodByPod
    intent: Get the status of a pod in a namespace
    question: Is a particular pod in my instance up?
  phrasing_ops: 1
  slug: alokai-formerly-vue-storefront-instance-namespace-pod-pod-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The instance/{namespace}/pod/{pod}/log API from Alokai (formerly Vue Storefront) — 1 operation(s) for instance/{namespace}/pod/{pod}/log.
  name: Alokai (formerly Vue Storefront) Instance/{namespace}/pod/{pod}/log API
  phrasing_intents:
  - id: getInstanceByNamespacePodByPodLog
    intent: Fetch logs for a pod
    question: How do I read the logs of a pod in a namespace?
  phrasing_ops: 1
  slug: alokai-formerly-vue-storefront-instance-namespace-pod-pod-log-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The v2.2/admin/instance API from Alokai (formerly Vue Storefront) — 2 operation(s) for v2.2/admin/instance.
  name: Alokai (formerly Vue Storefront) v2.2/admin/instance API
  phrasing_intents:
  - id: postV22AdminInstance
    intent: Create an admin instance
    question: How do I set up an admin instance to access the instance admin API?
  - id: deleteV22AdminInstanceByNamespace
    intent: Delete an admin instance
    question: How do I delete an admin instance?
  - id: getV22AdminInstanceByNamespace
    intent: Get an admin instance
    question: What settings does an admin instance have?
  - id: patchV22AdminInstanceByNamespace
    intent: Update an admin instance by namespace
    question: Can I update an admin instance's settings by its namespace?
  phrasing_ops: 4
  slug: alokai-formerly-vue-storefront-v2-2-admin-instance-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The v2.2/instance/additional_application API from Alokai (formerly Vue Storefront) — 2 operation(s) for v2.2/instance/additional_application.
  name: Alokai (formerly Vue Storefront) v2.2/instance/additional_application API
  phrasing_intents:
  - id: postV22InstanceByInstanceAdditionalApplication
    intent: Add an application to an instance
    question: How do I add an additional application to a storefront instance?
  - id: deleteV22InstanceByInstanceAdditionalApplicationByAdditionalApplicationName
    intent: Remove an additional application from an instance
    question: How do I uninstall an additional application from an instance?
  - id: getV22InstanceByInstanceAdditionalApplicationByAdditionalApplicationName
    intent: Get an additional application on an instance
    question: Is an additional application installed on my instance?
  - id: putV22InstanceByInstanceAdditionalApplicationByAdditionalApplicationName
    intent: Change an instance's application
    question: How do I replace or update an application already on an instance?
  phrasing_ops: 4
  slug: alokai-formerly-vue-storefront-v2-2-instance-additional-application-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The v2.2/instance API from Alokai (formerly Vue Storefront) — 1 operation(s) for v2.2/instance.
  name: Alokai (formerly Vue Storefront) v2.2/instance API
  phrasing_intents:
  - id: deleteV22InstanceByNamespace
    intent: Delete a V2.2 instance
    question: How do I delete a V2.2 instance?
  - id: getV22InstanceByNamespace
    intent: Get a V2.2 instance
    question: How do I look up a V2.2 instance by its namespace?
  - id: patchV22InstanceByNamespace
    intent: Update a V2.2 instance
    question: How do I update an existing V2.2 instance?
  phrasing_ops: 3
  slug: alokai-formerly-vue-storefront-v2-2-instance-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The v2.2/instance/{namespace}/env_vars API from Alokai (formerly Vue Storefront) — 4 operation(s) for v2.2/instance/{namespace}/env_vars.
  name: Alokai (formerly Vue Storefront) v2.2/instance/{namespace}/env_vars API
  phrasing_intents:
  - id: deleteV22InstanceByInstanceEnvVarsAdditionalAppsByAppIdByEnvVar
    intent: Delete an additional app's environment variable
    question: How do I remove an environment variable from an additional app instance?
  - id: deleteV22InstanceByInstanceEnvVarsDatadogByEnvVar
    intent: Delete a Datadog instance's environment variable
    question: How do I remove a Datadog env var from an instance?
  - id: deleteV22InstanceByInstanceEnvVarsVsfByEnvVar
    intent: Delete a Vue Storefront instance's environment variable
    question: How do I remove an env var from a Vue Storefront instance?
  - id: deleteV22InstanceByInstanceEnvVarsVsfApiByEnvVar
    intent: Delete a Vue Storefront API instance's env var
    question: How do I remove an env var from the Vue Storefront API instance?
  phrasing_ops: 4
  slug: alokai-formerly-vue-storefront-v2-2-instance-namespace-env-vars-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The v2.2/instance/{namespace}/pod/{pod} API from Alokai (formerly Vue Storefront) — 1 operation(s) for v2.2/instance/{namespace}/pod/{pod}.
  name: Alokai (formerly Vue Storefront) v2.2/instance/{namespace}/pod/{pod} API
  phrasing_intents:
  - id: getV22InstanceByNamespacePodByPod
    intent: Get a pod in a namespace
    question: How do I look up a pod's details in a namespace?
  phrasing_ops: 1
  slug: alokai-formerly-vue-storefront-v2-2-instance-namespace-pod-pod-api
- baseURL: https://farmer.vuestorefront.cloud
  baseurl_source: declared
  description: The v2.2/instance/{namespace}/pods API from Alokai (formerly Vue Storefront) — 1 operation(s) for v2.2/instance/{namespace}/pods.
  name: Alokai (formerly Vue Storefront) v2.2/instance/{namespace}/pods API
  phrasing_intents:
  - id: getV22InstanceByNamespacePods
    intent: List the pods of an instance
    question: Which pods are running on my instance?
  phrasing_ops: 1
  slug: alokai-formerly-vue-storefront-v2-2-instance-namespace-pods-api
artifact_total: 43
collections:
- collection_type: open
  name: farmer cdn API
  slug: open-alokai-formerly-vue-storefront-cdn-api
- collection_type: open
  name: farmer cdn deploy_check API
  slug: open-alokai-formerly-vue-storefront-deploy-check-api
- collection_type: open
  name: farmer cdn flush_cache API
  slug: open-alokai-formerly-vue-storefront-flush-cache-api
- collection_type: open
  name: farmer cdn Healthz API
  slug: open-alokai-formerly-vue-storefront-healthz-api
- collection_type: open
  name: farmer cdn Instance API
  slug: open-alokai-formerly-vue-storefront-instance-api
- collection_type: open
  name: farmer cdn instance/{namespace} API
  slug: open-alokai-formerly-vue-storefront-instance-namespace-api
- collection_type: open
  name: farmer cdn instance/{namespace}/exists API
  slug: open-alokai-formerly-vue-storefront-instance-namespace-exists-api
- collection_type: open
  name: farmer cdn instance/{namespace}/ingresses API
  slug: open-alokai-formerly-vue-storefront-instance-namespace-ingresses-api
- collection_type: open
  name: farmer cdn instance/{namespace}/kube_config API
  slug: open-alokai-formerly-vue-storefront-instance-namespace-kube-config-api
- collection_type: open
  name: farmer cdn instance/{namespace}/pod API
  slug: open-alokai-formerly-vue-storefront-instance-namespace-pod-api
- collection_type: open
  name: farmer cdn instance/{namespace}/pod/{pod} API
  slug: open-alokai-formerly-vue-storefront-instance-namespace-pod-pod-api
- collection_type: open
  name: farmer cdn instance/{namespace}/pod/{pod}/log API
  slug: open-alokai-formerly-vue-storefront-instance-namespace-pod-pod-log-api
- collection_type: open
  name: farmer cdn v2.2/admin/instance API
  slug: open-alokai-formerly-vue-storefront-v2-2-admin-instance-api
- collection_type: open
  name: farmer cdn v2.2/instance/additional_application API
  slug: open-alokai-formerly-vue-storefront-v2-2-instance-additional-application-api
- collection_type: open
  name: farmer cdn v2.2/instance API
  slug: open-alokai-formerly-vue-storefront-v2-2-instance-api
- collection_type: open
  name: farmer cdn v2.2/instance/{namespace}/env_vars API
  slug: open-alokai-formerly-vue-storefront-v2-2-instance-namespace-env-vars-api
- collection_type: open
  name: farmer cdn v2.2/instance/{namespace}/pod/{pod} API
  slug: open-alokai-formerly-vue-storefront-v2-2-instance-namespace-pod-pod-api
- collection_type: open
  name: farmer cdn v2.2/instance/{namespace}/pods API
  slug: open-alokai-formerly-vue-storefront-v2-2-instance-namespace-pods-api
common:
- group: commercial
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/plans/alokai-formerly-vue-storefront-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alokai-formerly-vue-storefront-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/capabilities/alokai-formerly-vue-storefront-capability-edges.yml
  title: Alokai (formerly Vue Storefront) Business Capability Map
  type: CapabilityMap
  url: capabilities/alokai-formerly-vue-storefront-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/mcp/alokai-formerly-vue-storefront-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/alokai-formerly-vue-storefront-mcp.yml
- group: other
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/overlays/alokai-formerly-vue-storefront-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alokai-formerly-vue-storefront-cloud-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://alokai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alokai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.alokai.com/cloud/api/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alokai.com/general/starting-new-project
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.alokai.com/
- group: company
  title: ''
  type: Blog
  url: https://alokai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://alokai.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://alokai.com/request-demo
- group: operate
  title: ''
  type: Support
  url: https://alokai.com/contact/sales
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alokai.com/legal-directory
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alokai.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vuestorefront
- group: operate
  title: ''
  type: StatusPage
  url: https://status.alokai.com
- group: build
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/packages/alokai-formerly-vue-storefront-packages.yml
  title: ''
  type: Packages
  url: packages/alokai-formerly-vue-storefront-packages.yml
- group: build
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/packages/alokai-formerly-vue-storefront-packages.yml
  title: ''
  type: SDKs
  url: packages/alokai-formerly-vue-storefront-packages.yml
- group: build
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/cli/alokai-formerly-vue-storefront-cli.yml
  title: ''
  type: CLI
  url: cli/alokai-formerly-vue-storefront-cli.yml
- group: design
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/components/alokai-formerly-vue-storefront-components.yml
  title: ''
  type: Components
  url: components/alokai-formerly-vue-storefront-components.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.alokai.com/alokai-changelog
- group: operate
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/changelog/alokai-formerly-vue-storefront-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alokai-formerly-vue-storefront-changelog.yml
- group: design
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/lifecycle/alokai-formerly-vue-storefront-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alokai-formerly-vue-storefront-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/conventions/alokai-formerly-vue-storefront-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alokai-formerly-vue-storefront-conventions.yml
- group: design
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/conformance/alokai-formerly-vue-storefront-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alokai-formerly-vue-storefront-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/llms/alokai-formerly-vue-storefront-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alokai-formerly-vue-storefront-llms.txt
- group: agent
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/well-known/alokai-formerly-vue-storefront-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alokai-formerly-vue-storefront-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/security/alokai-formerly-vue-storefront-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alokai-formerly-vue-storefront-domain-security.yml
- group: other
  href: https://artifacts.apis.io/alokai-formerly-vue-storefront/privacy/alokai-formerly-vue-storefront-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alokai-formerly-vue-storefront-privacy-policy.yml
created: '2026-07-17'
description: Alokai (formerly Vue Storefront) is a Frontend-as-a-Service platform for composable, headless commerce. It connects enterprise ecommerce backends (SAP Commerce Cloud, Salesforce, Adobe Commerce/Magento, commercetools, BigCommerce, Shopware and others) to fast, customizable storefronts through the Alokai SDK, a server-side Middleware layer, a Unified Data Layer, the StorefrontUI component library, and Alokai Cloud hosting managed via the Alokai Console. The Alokai Cloud API ("farmer", OpenAPI 3.0) programmatically manages cloud instances, deployments, pods, ingresses, CDN cache and environment variables, authenticated with X-Api-Key and X-User-Id headers.
finops:
- has_sources: true
  method: derived
  name: Alokai (formerly Vue Storefront) Finops
  primary_unit: ''
  service_category: ''
  slug: alokai-formerly-vue-storefront-finops
  template: true
image: https://images.contentstack.io/v3/assets/bltb1a38d5d52a9d1a1/bltd2e8b4aaef77df33/65f899d60c744de1117c17ef/OG_Product_Overview_(1).png
layout: provider
modified: '2026-07-17'
name: Alokai (formerly Vue Storefront)
nav: Providers
network: true
overview: 'Alokai (formerly Vue Storefront) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including cdn API, deploy_check API, Flush Cache API, and 15 more. Tagged areas include Company, Software-as-a-Service, E-Commerce, Composable Commerce, and Headless Commerce.


  The Alokai (formerly Vue Storefront) catalog on APIs.io includes 1 Spectral governance ruleset.


  Alokai (formerly Vue Storefront)''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 24 more developer resources.'
plans:
- name: Alokai (formerly Vue Storefront) Plans Pricing
  plan_count: 1
  slug: alokai-formerly-vue-storefront-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Alokai (formerly Vue Storefront) API Rules
  rule_count: 33
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 5
  slug: alokai-formerly-vue-storefront-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.21
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 44.0
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 49.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alokai-formerly-vue-storefront/alokai-formerly-vue-storefront-2026-07-25T195748.png
security:
- kind: authentication
  name: Alokai (formerly Vue Storefront) Authentication
  slug: alokai-formerly-vue-storefront-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Alokai (formerly Vue Storefront) Domain Security
  slug: alokai-formerly-vue-storefront-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Invalidate Alokai Cloud CDN cache
  slug: alokai-invalidate-cdn-cache
  url: https://artifacts.apis.io/alokai-formerly-vue-storefront/skills/alokai-invalidate-cdn-cache.md
- name: Verify an Alokai Cloud deployment and check instance health
  slug: alokai-verify-deployment-and-check-health
  url: https://artifacts.apis.io/alokai-formerly-vue-storefront/skills/alokai-verify-deployment-and-check-health.md
slug: alokai-formerly-vue-storefront
tags:
- Company
- Software-as-a-Service
- E-Commerce
- Composable Commerce
- Headless Commerce
- Frontend as a Service
- Storefront
- SDK
- Middleware
- Cloud Hosting
website: https://alokai.com/
---
