---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 1
  name: Amazon Transfer Family Agentic Access
  operation_count: 71
  slug: amazon-transfer-family-agentic-access
  summary_line: 71 operations · 58 acting · 1 human-in-the-loop
api_count: 71
apis:
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The CreateAccess API from Amazon Transfer Family — 1 operation(s) for createaccess.
  name: Amazon Transfer Family CreateAccess API
  phrasing_intents:
  - id: CreateAccess
    intent: Give directory users access to a server
    question: How do I let a group of users upload and download files on my Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-createaccess-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The CreateAgreement API from Amazon Transfer Family — 1 operation(s) for createagreement.
  name: Amazon Transfer Family CreateAgreement API
  phrasing_intents:
  - id: CreateAgreement
    intent: Create an AS2 trading partner agreement
    question: How do I set up an AS2 agreement between my server and a trading partner?
  phrasing_ops: 1
  slug: amazon-transfer-family-createagreement-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The CreateConnector API from Amazon Transfer Family — 1 operation(s) for createconnector.
  name: Amazon Transfer Family CreateConnector API
  phrasing_intents:
  - id: CreateConnector
    intent: Create an AS2 or SFTP connector
    question: How do I send files to an AS2 server with Transfer Family?
  phrasing_ops: 1
  slug: amazon-transfer-family-createconnector-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The CreateProfile API from Amazon Transfer Family — 1 operation(s) for createprofile.
  name: Amazon Transfer Family CreateProfile API
  phrasing_intents:
  - id: CreateProfile
    intent: Create an AS2 local or partner profile
    question: How do I set up a partner profile for AS2 transfers?
  phrasing_ops: 1
  slug: amazon-transfer-family-createprofile-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The CreateServer API from Amazon Transfer Family — 1 operation(s) for createserver.
  name: Amazon Transfer Family CreateServer API
  phrasing_intents:
  - id: CreateServer
    intent: Create a file transfer server
    question: How do I create an SFTP or FTP server that auto-scales?
  phrasing_ops: 1
  slug: amazon-transfer-family-createserver-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The CreateUser API from Amazon Transfer Family — 1 operation(s) for createuser.
  name: Amazon Transfer Family CreateUser API
  phrasing_intents:
  - id: CreateUser
    intent: Create a user on an SFTP server
    question: How do I add a user to an SFTP server so they can upload files?
  phrasing_ops: 1
  slug: amazon-transfer-family-createuser-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The CreateWebApp API from Amazon Transfer Family — 1 operation(s) for createwebapp.
  name: Amazon Transfer Family CreateWebApp API
  phrasing_intents:
  - id: CreateWebApp
    intent: Create a Transfer Family web app
    question: How do I create a web app for my users to upload files over SFTP or FTPS?
  phrasing_ops: 1
  slug: amazon-transfer-family-createwebapp-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The CreateWorkflow API from Amazon Transfer Family — 1 operation(s) for createworkflow.
  name: Amazon Transfer Family CreateWorkflow API
  phrasing_intents:
  - id: CreateWorkflow
    intent: Create a file transfer workflow
    question: How do I define a series of steps a file transfer takes after it lands?
  phrasing_ops: 1
  slug: amazon-transfer-family-createworkflow-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DeleteAccess API from Amazon Transfer Family — 1 operation(s) for deleteaccess.
  name: Amazon Transfer Family DeleteAccess API
  phrasing_intents:
  - id: DeleteAccess
    intent: Delete a user's access to a server
    question: How do I remove a user's access to a Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-deleteaccess-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DeleteAgreement API from Amazon Transfer Family — 1 operation(s) for deleteagreement.
  name: Amazon Transfer Family DeleteAgreement API
  phrasing_intents:
  - id: DeleteAgreement
    intent: Delete an SFTP agreement
    question: How do I remove an agreement from a server?
  phrasing_ops: 1
  slug: amazon-transfer-family-deleteagreement-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DeleteCertificate API from Amazon Transfer Family — 1 operation(s) for deletecertificate.
  name: Amazon Transfer Family DeleteCertificate API
  phrasing_intents:
  - id: DeleteCertificate
    intent: Delete a certificate
    question: How do I remove a certificate from my Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-deletecertificate-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DeleteConnector API from Amazon Transfer Family — 1 operation(s) for deleteconnector.
  name: Amazon Transfer Family DeleteConnector API
  phrasing_intents:
  - id: DeleteConnector
    intent: Delete a Transfer Family connector
    question: How do I remove a connector from my Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-deleteconnector-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DeleteHostKey API from Amazon Transfer Family — 1 operation(s) for deletehostkey.
  name: Amazon Transfer Family DeleteHostKey API
  phrasing_intents:
  - id: DeleteHostKey
    intent: Delete a host key from a server
    question: How do I remove a host key from an SFTP server?
  phrasing_ops: 1
  slug: amazon-transfer-family-deletehostkey-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DeleteProfile API from Amazon Transfer Family — 1 operation(s) for deleteprofile.
  name: Amazon Transfer Family DeleteProfile API
  phrasing_intents:
  - id: DeleteProfile
    intent: Delete a Transfer Family profile
    question: How do I remove a custom SFTP profile from Transfer Family?
  phrasing_ops: 1
  slug: amazon-transfer-family-deleteprofile-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DeleteServer API from Amazon Transfer Family — 1 operation(s) for deleteserver.
  name: Amazon Transfer Family DeleteServer API
  phrasing_intents:
  - id: DeleteServer
    intent: Delete a file transfer server
    question: How do I delete a file transfer enabled server in Transfer Family?
  phrasing_ops: 1
  slug: amazon-transfer-family-deleteserver-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DeleteSshPublicKey API from Amazon Transfer Family — 1 operation(s) for deletesshpublickey.
  name: Amazon Transfer Family DeleteSshPublicKey API
  phrasing_intents:
  - id: DeleteSshPublicKey
    intent: Delete a user's SSH public key
    question: How do I remove an SSH public key from a user's account?
  phrasing_ops: 1
  slug: amazon-transfer-family-deletesshpublickey-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DeleteUser API from Amazon Transfer Family — 1 operation(s) for deleteuser.
  name: Amazon Transfer Family DeleteUser API
  phrasing_intents:
  - id: DeleteUser
    intent: Delete a user from a Transfer Family server
    question: How do I remove a user from a file transfer server?
  phrasing_ops: 1
  slug: amazon-transfer-family-deleteuser-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DeleteWebApp API from Amazon Transfer Family — 1 operation(s) for deletewebapp.
  name: Amazon Transfer Family DeleteWebApp API
  phrasing_intents:
  - id: DeleteWebApp
    intent: Delete a web app
    question: How do I delete a web app from Transfer Family?
  phrasing_ops: 1
  slug: amazon-transfer-family-deletewebapp-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DeleteWebAppCustomization API from Amazon Transfer Family — 1 operation(s) for deletewebappcustomization.
  name: Amazon Transfer Family DeleteWebAppCustomization API
  phrasing_intents:
  - id: DeleteWebAppCustomization
    intent: Delete a web app's customization
    question: How do I remove the custom branding from a web app?
  phrasing_ops: 1
  slug: amazon-transfer-family-deletewebappcustomization-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DeleteWorkflow API from Amazon Transfer Family — 1 operation(s) for deleteworkflow.
  name: Amazon Transfer Family DeleteWorkflow API
  phrasing_intents:
  - id: DeleteWorkflow
    intent: Delete a file transfer workflow
    question: How do I delete a workflow I no longer use?
  phrasing_ops: 1
  slug: amazon-transfer-family-deleteworkflow-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DescribeAccess API from Amazon Transfer Family — 1 operation(s) for describeaccess.
  name: Amazon Transfer Family DescribeAccess API
  phrasing_intents:
  - id: DescribeAccess
    intent: Describe an access assigned to a server
    question: What properties are assigned to a specific access on my Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-describeaccess-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DescribeAgreement API from Amazon Transfer Family — 1 operation(s) for describeagreement.
  name: Amazon Transfer Family DescribeAgreement API
  phrasing_intents:
  - id: DescribeAgreement
    intent: Describe an SFTP agreement
    question: What are the details of an SFTP agreement I created?
  phrasing_ops: 1
  slug: amazon-transfer-family-describeagreement-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DescribeCertificate API from Amazon Transfer Family — 1 operation(s) for describecertificate.
  name: Amazon Transfer Family DescribeCertificate API
  phrasing_intents:
  - id: DescribeCertificate
    intent: Describe an imported certificate
    question: What does AWS Transfer Family know about a certificate I imported?
  phrasing_ops: 1
  slug: amazon-transfer-family-describecertificate-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DescribeExecution API from Amazon Transfer Family — 1 operation(s) for describeexecution.
  name: Amazon Transfer Family DescribeExecution API
  phrasing_intents:
  - id: DescribeExecution
    intent: Describe a workflow execution
    question: How do I check the progress of a workflow execution?
  phrasing_ops: 1
  slug: amazon-transfer-family-describeexecution-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DescribeHostKey API from Amazon Transfer Family — 1 operation(s) for describehostkey.
  name: Amazon Transfer Family DescribeHostKey API
  phrasing_intents:
  - id: DescribeHostKey
    intent: Get a host key's details
    question: Which host key is stored on my SFTP server?
  phrasing_ops: 1
  slug: amazon-transfer-family-describehostkey-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DescribeProfile API from Amazon Transfer Family — 1 operation(s) for describeprofile.
  name: Amazon Transfer Family DescribeProfile API
  phrasing_intents:
  - id: DescribeProfile
    intent: Get a Transfer Family profile
    question: How do I look up the details of a transfer profile by its ID?
  phrasing_ops: 1
  slug: amazon-transfer-family-describeprofile-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DescribeSecurityPolicy API from Amazon Transfer Family — 1 operation(s) for describesecuritypolicy.
  name: Amazon Transfer Family DescribeSecurityPolicy API
  phrasing_intents:
  - id: DescribeSecurityPolicy
    intent: Describe a security policy
    question: Which cipher and MAC settings does a given security policy use?
  phrasing_ops: 1
  slug: amazon-transfer-family-describesecuritypolicy-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DescribeServer API from Amazon Transfer Family — 1 operation(s) for describeserver.
  name: Amazon Transfer Family DescribeServer API
  phrasing_intents:
  - id: DescribeServer
    intent: Describe a Transfer Family server
    question: What are the properties of a file transfer server?
  phrasing_ops: 1
  slug: amazon-transfer-family-describeserver-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DescribeUser API from Amazon Transfer Family — 1 operation(s) for describeuser.
  name: Amazon Transfer Family DescribeUser API
  phrasing_intents:
  - id: DescribeUser
    intent: Describe a user on a Transfer Family server
    question: What properties are set on a user assigned to a Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-describeuser-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DescribeWebApp API from Amazon Transfer Family — 1 operation(s) for describewebapp.
  name: Amazon Transfer Family DescribeWebApp API
  phrasing_intents:
  - id: DescribeWebApp
    intent: Describe a Transfer Family web app
    question: How do I see the endpoint configuration of a Transfer Family web app?
  phrasing_ops: 1
  slug: amazon-transfer-family-describewebapp-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DescribeWebAppCustomization API from Amazon Transfer Family — 1 operation(s) for describewebappcustomization.
  name: Amazon Transfer Family DescribeWebAppCustomization API
  phrasing_intents:
  - id: DescribeWebAppCustomization
    intent: Describe a web app customization
    question: What branding and settings are applied to a custom web app?
  phrasing_ops: 1
  slug: amazon-transfer-family-describewebappcustomization-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The DescribeWorkflow API from Amazon Transfer Family — 1 operation(s) for describeworkflow.
  name: Amazon Transfer Family DescribeWorkflow API
  phrasing_intents:
  - id: DescribeWorkflow
    intent: Describe a file transfer workflow
    question: What are the steps and triggers of a given workflow?
  phrasing_ops: 1
  slug: amazon-transfer-family-describeworkflow-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ImportCertificate API from Amazon Transfer Family — 1 operation(s) for importcertificate.
  name: Amazon Transfer Family ImportCertificate API
  phrasing_intents:
  - id: ImportCertificate
    intent: Import an AS2 signing or encryption certificate
    question: How do I import a signing certificate for AS2 profiles?
  phrasing_ops: 1
  slug: amazon-transfer-family-importcertificate-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ImportHostKey API from Amazon Transfer Family — 1 operation(s) for importhostkey.
  name: Amazon Transfer Family ImportHostKey API
  phrasing_intents:
  - id: ImportHostKey
    intent: Import an SSH host key into a server
    question: How do I add an SSH host key to a Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-importhostkey-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ImportSshPublicKey API from Amazon Transfer Family — 1 operation(s) for importsshpublickey.
  name: Amazon Transfer Family ImportSshPublicKey API
  phrasing_intents:
  - id: ImportSshPublicKey
    intent: Add an SSH public key to a user
    question: How do I let a user log in to a Transfer Family server with an SSH key?
  phrasing_ops: 1
  slug: amazon-transfer-family-importsshpublickey-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ListAccesses API from Amazon Transfer Family — 1 operation(s) for listaccesses.
  name: Amazon Transfer Family ListAccesses API
  phrasing_intents:
  - id: ListAccesses
    intent: List user accesses on a server
    question: Which users have access to my Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-listaccesses-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ListAgreements API from Amazon Transfer Family — 1 operation(s) for listagreements.
  name: Amazon Transfer Family ListAgreements API
  phrasing_intents:
  - id: ListAgreements
    intent: List agreements on a server
    question: Which agreements are configured on my Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-listagreements-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ListCertificates API from Amazon Transfer Family — 1 operation(s) for listcertificates.
  name: Amazon Transfer Family ListCertificates API
  phrasing_intents:
  - id: ListCertificates
    intent: List imported certificates
    question: Which certificates have I imported into Transfer Family?
  phrasing_ops: 1
  slug: amazon-transfer-family-listcertificates-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ListExecutions API from Amazon Transfer Family — 1 operation(s) for listexecutions.
  name: Amazon Transfer Family ListExecutions API
  phrasing_intents:
  - id: ListExecutions
    intent: List in-progress workflow executions
    question: Which file transfers are still running in a workflow?
  phrasing_ops: 1
  slug: amazon-transfer-family-listexecutions-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ListFileTransferResults API from Amazon Transfer Family — 1 operation(s) for listfiletransferresults.
  name: Amazon Transfer Family ListFileTransferResults API
  phrasing_intents:
  - id: ListFileTransferResults
    intent: List results of a file transfer
    question: How do I see which files succeeded or failed in a file transfer?
  phrasing_ops: 1
  slug: amazon-transfer-family-listfiletransferresults-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ListHostKeys API from Amazon Transfer Family — 1 operation(s) for listhostkeys.
  name: Amazon Transfer Family ListHostKeys API
  phrasing_intents:
  - id: ListHostKeys
    intent: List host keys for a server
    question: What host keys are stored on my SFTP server?
  phrasing_ops: 1
  slug: amazon-transfer-family-listhostkeys-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ListSecurityPolicies API from Amazon Transfer Family — 1 operation(s) for listsecuritypolicies.
  name: Amazon Transfer Family ListSecurityPolicies API
  phrasing_intents:
  - id: ListSecurityPolicies
    intent: List security policies
    question: Which security policies are attached to my SFTP connectors?
  phrasing_ops: 1
  slug: amazon-transfer-family-listsecuritypolicies-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ListUsers API from Amazon Transfer Family — 1 operation(s) for listusers.
  name: Amazon Transfer Family ListUsers API
  phrasing_intents:
  - id: ListUsers
    intent: List users on a Transfer Family server
    question: Which users are assigned to a Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-listusers-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ListWebApps API from Amazon Transfer Family — 1 operation(s) for listwebapps.
  name: Amazon Transfer Family ListWebApps API
  phrasing_intents:
  - id: ListWebApps
    intent: List Transfer Family web apps
    question: Which web apps are configured for my AWS Transfer Family account?
  phrasing_ops: 1
  slug: amazon-transfer-family-listwebapps-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The ListWorkflows API from Amazon Transfer Family — 1 operation(s) for listworkflows.
  name: Amazon Transfer Family ListWorkflows API
  phrasing_intents:
  - id: ListWorkflows
    intent: List SFTP workflows
    question: Which SFTP workflows are configured in my account?
  phrasing_ops: 1
  slug: amazon-transfer-family-listworkflows-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The SendWorkflowStepState API from Amazon Transfer Family — 1 operation(s) for sendworkflowstepstate.
  name: Amazon Transfer Family SendWorkflowStepState API
  phrasing_intents:
  - id: SendWorkflowStepState
    intent: Send a callback for a custom workflow step
    question: How do I tell Transfer Family whether a Lambda step in my workflow succeeded?
  phrasing_ops: 1
  slug: amazon-transfer-family-sendworkflowstepstate-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The StartDirectoryListing API from Amazon Transfer Family — 1 operation(s) for startdirectorylisting.
  name: Amazon Transfer Family StartDirectoryListing API
  phrasing_intents:
  - id: StartDirectoryListing
    intent: List files from an SFTP directory
    question: How do I list the files on an SFTP server and save them to S3?
  phrasing_ops: 1
  slug: amazon-transfer-family-startdirectorylisting-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The StartFileTransfer API from Amazon Transfer Family — 1 operation(s) for startfiletransfer.
  name: Amazon Transfer Family StartFileTransfer API
  phrasing_intents:
  - id: StartFileTransfer
    intent: Start an AS2 or SFTP file transfer
    question: How do I send files from my S3 bucket to a partner's AS2 server?
  phrasing_ops: 1
  slug: amazon-transfer-family-startfiletransfer-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The StartRemoteDelete API from Amazon Transfer Family — 1 operation(s) for startremotedelete.
  name: Amazon Transfer Family StartRemoteDelete API
  phrasing_intents:
  - id: StartRemoteDelete
    intent: Delete a file or directory on the remote server
    question: How do I delete a file from the remote SFTP server?
  phrasing_ops: 1
  slug: amazon-transfer-family-startremotedelete-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The StartRemoteMove API from Amazon Transfer Family — 1 operation(s) for startremotemove.
  name: Amazon Transfer Family StartRemoteMove API
  phrasing_intents:
  - id: StartRemoteMove
    intent: Move or rename a file on the remote server
    question: How do I move a file from one directory to another on the remote SFTP server?
  phrasing_ops: 1
  slug: amazon-transfer-family-startremotemove-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The StartServer API from Amazon Transfer Family — 1 operation(s) for startserver.
  name: Amazon Transfer Family StartServer API
  phrasing_intents:
  - id: StartServer
    intent: Start a file transfer server
    question: How do I bring an OFFLINE SFTP or FTP server online?
  phrasing_ops: 1
  slug: amazon-transfer-family-startserver-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The StopServer API from Amazon Transfer Family — 1 operation(s) for stopserver.
  name: Amazon Transfer Family StopServer API
  phrasing_intents:
  - id: StopServer
    intent: Stop a file transfer server
    question: How do I take a file transfer server offline?
  phrasing_ops: 1
  slug: amazon-transfer-family-stopserver-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The TestConnection API from Amazon Transfer Family — 1 operation(s) for testconnection.
  name: Amazon Transfer Family TestConnection API
  phrasing_intents:
  - id: TestConnection
    intent: Test an SFTP connector
    question: Is my SFTP connector set up correctly?
  phrasing_ops: 1
  slug: amazon-transfer-family-testconnection-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The TestIdentityProvider API from Amazon Transfer Family — 1 operation(s) for testidentityprovider.
  name: Amazon Transfer Family TestIdentityProvider API
  phrasing_intents:
  - id: TestIdentityProvider
    intent: Test a server's identity provider
    question: Is my SFTP server's directory service authentication working?
  phrasing_ops: 1
  slug: amazon-transfer-family-testidentityprovider-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The UpdateAccess API from Amazon Transfer Family — 1 operation(s) for updateaccess.
  name: Amazon Transfer Family UpdateAccess API
  phrasing_intents:
  - id: UpdateAccess
    intent: Update a user's access on a server
    question: How do I change the home directory or IAM role for a user on a Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-updateaccess-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The UpdateAgreement API from Amazon Transfer Family — 1 operation(s) for updateagreement.
  name: Amazon Transfer Family UpdateAgreement API
  phrasing_intents:
  - id: UpdateAgreement
    intent: Update an AS2 or SFTP agreement
    question: Can I change the landing directory of an existing AS2 agreement?
  phrasing_ops: 1
  slug: amazon-transfer-family-updateagreement-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The UpdateCertificate API from Amazon Transfer Family — 1 operation(s) for updatecertificate.
  name: Amazon Transfer Family UpdateCertificate API
  phrasing_intents:
  - id: UpdateCertificate
    intent: Update a certificate's active and inactive dates
    question: How do I change when a certificate becomes active or inactive?
  phrasing_ops: 1
  slug: amazon-transfer-family-updatecertificate-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The UpdateConnector API from Amazon Transfer Family — 1 operation(s) for updateconnector.
  name: Amazon Transfer Family UpdateConnector API
  phrasing_intents:
  - id: UpdateConnector
    intent: Update a file transfer connector
    question: Can I change the URL or security policy of an existing connector?
  phrasing_ops: 1
  slug: amazon-transfer-family-updateconnector-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The UpdateHostKey API from Amazon Transfer Family — 1 operation(s) for updatehostkey.
  name: Amazon Transfer Family UpdateHostKey API
  phrasing_intents:
  - id: UpdateHostKey
    intent: Update a host key on a server
    question: How do I change the description of an existing host key?
  phrasing_ops: 1
  slug: amazon-transfer-family-updatehostkey-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The UpdateServer API from Amazon Transfer Family — 1 operation(s) for updateserver.
  name: Amazon Transfer Family UpdateServer API
  phrasing_intents:
  - id: UpdateServer
    intent: Update a file transfer server's properties
    question: How do I change the security policy or protocols of an existing SFTP server?
  phrasing_ops: 1
  slug: amazon-transfer-family-updateserver-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The UpdateUser API from Amazon Transfer Family — 1 operation(s) for updateuser.
  name: Amazon Transfer Family UpdateUser API
  phrasing_intents:
  - id: UpdateUser
    intent: Update a user's home directory and role
    question: How do I change a user's home directory on a Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-updateuser-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The UpdateWebApp API from Amazon Transfer Family — 1 operation(s) for updatewebapp.
  name: Amazon Transfer Family UpdateWebApp API
  phrasing_intents:
  - id: UpdateWebApp
    intent: Update a Transfer Family web app
    question: How do I change the access endpoint URL of a Transfer Family web app?
  phrasing_ops: 1
  slug: amazon-transfer-family-updatewebapp-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The UpdateWebAppCustomization API from Amazon Transfer Family — 1 operation(s) for updatewebappcustomization.
  name: Amazon Transfer Family UpdateWebAppCustomization API
  phrasing_intents:
  - id: UpdateWebAppCustomization
    intent: Customize the web app's title and logo
    question: How do I change the logo shown in my Transfer Family web app?
  phrasing_ops: 1
  slug: amazon-transfer-family-updatewebappcustomization-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The Describe Connector API from Amazon Transfer Family — 1 operation(s) for describe connector.
  name: Amazon Transfer Family Describe Connector API
  phrasing_intents:
  - id: DescribeConnector
    intent: Describe a file transfer connector
    question: What are the settings of a connector I created in Transfer Family?
  phrasing_ops: 1
  slug: amazon-transfer-family-describe-connector-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The List Connectors API from Amazon Transfer Family — 1 operation(s) for list connectors.
  name: Amazon Transfer Family List Connectors API
  phrasing_intents:
  - id: ListConnectors
    intent: List SFTP and FTPS connectors
    question: Which SFTP or FTPS connectors are configured in my Region?
  phrasing_ops: 1
  slug: amazon-transfer-family-list-connectors-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The List Profiles API from Amazon Transfer Family — 1 operation(s) for list profiles.
  name: Amazon Transfer Family List Profiles API
  phrasing_intents:
  - id: ListProfiles
    intent: List SFTP profiles
    question: Which SFTP profiles are configured on my Transfer Family server?
  phrasing_ops: 1
  slug: amazon-transfer-family-list-profiles-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The List Servers API from Amazon Transfer Family — 1 operation(s) for list servers.
  name: Amazon Transfer Family List Servers API
  phrasing_intents:
  - id: ListServers
    intent: List SFTP servers in Transfer Family
    question: Which SFTP servers are configured on my Transfer Family account?
  phrasing_ops: 1
  slug: amazon-transfer-family-list-servers-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The List Tags For Resource API from Amazon Transfer Family — 1 operation(s) for list tags for resource.
  name: Amazon Transfer Family List Tags For Resource API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Transfer Family resource
    question: What tags are attached to a Transfer Family user, server or role?
  phrasing_ops: 1
  slug: amazon-transfer-family-list-tags-for-resource-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The Tag Resource API from Amazon Transfer Family — 1 operation(s) for tag resource.
  name: Amazon Transfer Family Tag Resource API
  phrasing_intents:
  - id: TagResource
    intent: Tag a Transfer Family resource
    question: How do I attach a tag to a Transfer Family user or server?
  phrasing_ops: 1
  slug: amazon-transfer-family-tag-resource-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The Untag Resource API from Amazon Transfer Family — 1 operation(s) for untag resource.
  name: Amazon Transfer Family Untag Resource API
  phrasing_intents:
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove a tag from a user, server or role?
  phrasing_ops: 1
  slug: amazon-transfer-family-untag-resource-api
- baseURL: https://transfer.amazonaws.com
  baseurl_source: declared
  description: The Update Profile API from Amazon Transfer Family — 1 operation(s) for update profile.
  name: Amazon Transfer Family Update Profile API
  phrasing_intents:
  - id: UpdateProfile
    intent: Update a file transfer profile
    question: Can I rotate the certificates on an existing transfer profile?
  phrasing_ops: 1
  slug: amazon-transfer-family-update-profile-api
artifact_total: 285
collections:
- collection_type: open
  name: Amazon Transfer Family CreateAccess API
  slug: open-amazon-transfer-family-createaccess-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess CreateAgreement API
  slug: open-amazon-transfer-family-createagreement-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess CreateConnector API
  slug: open-amazon-transfer-family-createconnector-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess CreateProfile API
  slug: open-amazon-transfer-family-createprofile-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess CreateServer API
  slug: open-amazon-transfer-family-createserver-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess CreateUser API
  slug: open-amazon-transfer-family-createuser-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess CreateWebApp API
  slug: open-amazon-transfer-family-createwebapp-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess CreateWorkflow API
  slug: open-amazon-transfer-family-createworkflow-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DeleteAccess API
  slug: open-amazon-transfer-family-deleteaccess-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DeleteAgreement API
  slug: open-amazon-transfer-family-deleteagreement-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DeleteCertificate API
  slug: open-amazon-transfer-family-deletecertificate-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DeleteConnector API
  slug: open-amazon-transfer-family-deleteconnector-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DeleteHostKey API
  slug: open-amazon-transfer-family-deletehostkey-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DeleteProfile API
  slug: open-amazon-transfer-family-deleteprofile-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DeleteServer API
  slug: open-amazon-transfer-family-deleteserver-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DeleteSshPublicKey API
  slug: open-amazon-transfer-family-deletesshpublickey-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DeleteUser API
  slug: open-amazon-transfer-family-deleteuser-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DeleteWebApp API
  slug: open-amazon-transfer-family-deletewebapp-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DeleteWebAppCustomization API
  slug: open-amazon-transfer-family-deletewebappcustomization-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DeleteWorkflow API
  slug: open-amazon-transfer-family-deleteworkflow-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeAccess API
  slug: open-amazon-transfer-family-describeaccess-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeAgreement API
  slug: open-amazon-transfer-family-describeagreement-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeCertificate API
  slug: open-amazon-transfer-family-describecertificate-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeConnector API
  slug: open-amazon-transfer-family-describeconnector-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeExecution API
  slug: open-amazon-transfer-family-describeexecution-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeHostKey API
  slug: open-amazon-transfer-family-describehostkey-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeProfile API
  slug: open-amazon-transfer-family-describeprofile-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeSecurityPolicy API
  slug: open-amazon-transfer-family-describesecuritypolicy-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeServer API
  slug: open-amazon-transfer-family-describeserver-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeUser API
  slug: open-amazon-transfer-family-describeuser-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeWebApp API
  slug: open-amazon-transfer-family-describewebapp-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeWebAppCustomization API
  slug: open-amazon-transfer-family-describewebappcustomization-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess DescribeWorkflow API
  slug: open-amazon-transfer-family-describeworkflow-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ImportCertificate API
  slug: open-amazon-transfer-family-importcertificate-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ImportHostKey API
  slug: open-amazon-transfer-family-importhostkey-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ImportSshPublicKey API
  slug: open-amazon-transfer-family-importsshpublickey-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListAccesses API
  slug: open-amazon-transfer-family-listaccesses-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListAgreements API
  slug: open-amazon-transfer-family-listagreements-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListCertificates API
  slug: open-amazon-transfer-family-listcertificates-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListConnectors API
  slug: open-amazon-transfer-family-listconnectors-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListExecutions API
  slug: open-amazon-transfer-family-listexecutions-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListFileTransferResults API
  slug: open-amazon-transfer-family-listfiletransferresults-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListHostKeys API
  slug: open-amazon-transfer-family-listhostkeys-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListProfiles API
  slug: open-amazon-transfer-family-listprofiles-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListSecurityPolicies API
  slug: open-amazon-transfer-family-listsecuritypolicies-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListServers API
  slug: open-amazon-transfer-family-listservers-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListTagsForResource API
  slug: open-amazon-transfer-family-listtagsforresource-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListUsers API
  slug: open-amazon-transfer-family-listusers-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListWebApps API
  slug: open-amazon-transfer-family-listwebapps-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess ListWorkflows API
  slug: open-amazon-transfer-family-listworkflows-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess SendWorkflowStepState API
  slug: open-amazon-transfer-family-sendworkflowstepstate-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess StartDirectoryListing API
  slug: open-amazon-transfer-family-startdirectorylisting-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess StartFileTransfer API
  slug: open-amazon-transfer-family-startfiletransfer-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess StartRemoteDelete API
  slug: open-amazon-transfer-family-startremotedelete-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess StartRemoteMove API
  slug: open-amazon-transfer-family-startremotemove-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess StartServer API
  slug: open-amazon-transfer-family-startserver-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess StopServer API
  slug: open-amazon-transfer-family-stopserver-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess TagResource API
  slug: open-amazon-transfer-family-tagresource-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess TestConnection API
  slug: open-amazon-transfer-family-testconnection-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess TestIdentityProvider API
  slug: open-amazon-transfer-family-testidentityprovider-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess UntagResource API
  slug: open-amazon-transfer-family-untagresource-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess UpdateAccess API
  slug: open-amazon-transfer-family-updateaccess-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess UpdateAgreement API
  slug: open-amazon-transfer-family-updateagreement-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess UpdateCertificate API
  slug: open-amazon-transfer-family-updatecertificate-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess UpdateConnector API
  slug: open-amazon-transfer-family-updateconnector-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess UpdateHostKey API
  slug: open-amazon-transfer-family-updatehostkey-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess UpdateProfile API
  slug: open-amazon-transfer-family-updateprofile-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess UpdateServer API
  slug: open-amazon-transfer-family-updateserver-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess UpdateUser API
  slug: open-amazon-transfer-family-updateuser-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess UpdateWebApp API
  slug: open-amazon-transfer-family-updatewebapp-api
- collection_type: open
  name: Amazon Transfer Family CreateAccess UpdateWebAppCustomization API
  slug: open-amazon-transfer-family-updatewebappcustomization-api
- collection_type: open
  name: Amazon Transfer Family
  slug: open-amazon-transfer-family
common:
- group: design
  href: https://artifacts.apis.io/amazon-transfer-family/rules/amazon-transfer-family-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-transfer-family-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-transfer-family/rules/amazon-transfer-family-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-transfer-family-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-transfer-family/json-ld/amazon-transfer-family-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-transfer-family-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-transfer-family/vocabulary/amazon-transfer-family-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-transfer-family-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-transfer-family/data-model/amazon-transfer-family-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-transfer-family-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-transfer-family/cli/amazon-transfer-family-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-transfer-family-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-transfer-family/changelog/amazon-transfer-family-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-transfer-family-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-transfer-family/conventions/amazon-transfer-family-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-transfer-family-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-transfer-family/lifecycle/amazon-transfer-family-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-transfer-family-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-transfer-family/errors/amazon-transfer-family-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-transfer-family-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-transfer-family/conformance/amazon-transfer-family-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-transfer-family-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-transfer-family/llms/amazon-transfer-family-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-transfer-family-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-transfer-family/well-known/amazon-transfer-family-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-transfer-family-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-transfer-family/well-known/amazon-transfer-family-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-transfer-family-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-transfer-family/hosts/amazon-transfer-family-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-transfer-family-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-transfer-family/vendors/amazon-transfer-family-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-transfer-family-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-transfer-family/packages/amazon-transfer-family-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-transfer-family-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-transfer-family/packages/amazon-transfer-family-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-transfer-family-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: auth
  href: https://artifacts.apis.io/amazon-transfer-family/authentication/amazon-transfer-family-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-transfer-family-authentication.yml
- group: operate
  href: https://artifacts.apis.io/amazon-transfer-family/rate-limits/amazon-transfer-family-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-transfer-family-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-transfer-family/finops/amazon-transfer-family-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-transfer-family-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/aws-transfer-family/pricing/
- group: commercial
  href: https://artifacts.apis.io/amazon-transfer-family/plans/amazon-transfer-family-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-transfer-family-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-transfer-family/capabilities/amazon-transfer-family-capability-edges.yml
  title: Amazon Transfer Family Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-transfer-family-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-transfer-family/agentic-access/amazon-transfer-family-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-transfer-family-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-transfer-family/security/amazon-transfer-family-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-transfer-family-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-transfer-family/security/amazon-transfer-family-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-transfer-family-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-transfer-family/security/amazon-transfer-family-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-transfer-family-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/aws-transfer-family/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/transfer/latest/userguide/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/transfer/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/transfer/latest/APIReference/Welcome.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: commercial
  href: https://artifacts.apis.io/amazon-transfer-family/terms/amazon-transfer-family-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-transfer-family-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-transfer-family/privacy/amazon-transfer-family-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-transfer-family-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-transfer-family/compliance/amazon-transfer-family-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-transfer-family-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-transfer-family/eligibility/amazon-transfer-family-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-transfer-family-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-transfer-family/ai-preferences/amazon-transfer-family-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-transfer-family-ai-preferences.yml
created: '2026-03-16'
description: AWS Transfer Family is a secure transfer service that enables you to transfer files into and out of AWS storage services. It supports SFTP, FTPS, and FTP protocols, providing a fully managed file transfer service with native integration to Amazon S3 and Amazon EFS. Its control-plane API (version 2018-11-05) manages servers, users, AS2 connectors, agreements, profiles and certificates, managed workflows and Transfer Family web apps.
examples:
- key_count: 2
  name: Amazon Transfer Family Example
  slug: amazon-transfer-family-example
features:
- description: Automate operational tasks with Amazon Transfer Family.
  name: Automation
- description: Programmatic access to Amazon Transfer Family resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon Transfer Family Finops
  primary_unit: message
  service_category: ''
  slug: amazon-transfer-family-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-transfer-family.png
json_schemas:
- name: CreateAccessRequest
  property_count: 8
  slug: amazon-transfer-family-create-access-request
- name: CreateAccessResponse
  property_count: 2
  slug: amazon-transfer-family-create-access-response
- name: CreateAgreementRequest
  property_count: 11
  slug: amazon-transfer-family-create-agreement-request
- name: CreateAgreementResponse
  property_count: 1
  slug: amazon-transfer-family-create-agreement-response
- name: CreateConnectorRequest
  property_count: 9
  slug: amazon-transfer-family-create-connector-request
- name: CreateConnectorResponse
  property_count: 1
  slug: amazon-transfer-family-create-connector-response
- name: CreateProfileRequest
  property_count: 4
  slug: amazon-transfer-family-create-profile-request
- name: CreateProfileResponse
  property_count: 1
  slug: amazon-transfer-family-create-profile-response
- name: CreateServerRequest
  property_count: 19
  slug: amazon-transfer-family-create-server-request
- name: CreateServerResponse
  property_count: 1
  slug: amazon-transfer-family-create-server-response
- name: CreateUserRequest
  property_count: 10
  slug: amazon-transfer-family-create-user-request
- name: CreateUserResponse
  property_count: 2
  slug: amazon-transfer-family-create-user-response
- name: CreateWebAppRequest
  property_count: 6
  slug: amazon-transfer-family-create-web-app-request
- name: CreateWebAppResponse
  property_count: 1
  slug: amazon-transfer-family-create-web-app-response
- name: CreateWorkflowRequest
  property_count: 5
  slug: amazon-transfer-family-create-workflow-request
- name: CreateWorkflowResponse
  property_count: 1
  slug: amazon-transfer-family-create-workflow-response
- name: DeleteAccessRequest
  property_count: 2
  slug: amazon-transfer-family-delete-access-request
- name: DeleteAgreementRequest
  property_count: 2
  slug: amazon-transfer-family-delete-agreement-request
- name: DeleteCertificateRequest
  property_count: 1
  slug: amazon-transfer-family-delete-certificate-request
- name: DeleteConnectorRequest
  property_count: 1
  slug: amazon-transfer-family-delete-connector-request
- name: DeleteHostKeyRequest
  property_count: 2
  slug: amazon-transfer-family-delete-host-key-request
- name: DeleteProfileRequest
  property_count: 1
  slug: amazon-transfer-family-delete-profile-request
- name: DeleteServerRequest
  property_count: 1
  slug: amazon-transfer-family-delete-server-request
- name: DeleteSshPublicKeyRequest
  property_count: 3
  slug: amazon-transfer-family-delete-ssh-public-key-request
- name: DeleteUserRequest
  property_count: 2
  slug: amazon-transfer-family-delete-user-request
- name: DeleteWebAppCustomizationRequest
  property_count: 1
  slug: amazon-transfer-family-delete-web-app-customization-request
- name: DeleteWebAppRequest
  property_count: 1
  slug: amazon-transfer-family-delete-web-app-request
- name: DeleteWorkflowRequest
  property_count: 1
  slug: amazon-transfer-family-delete-workflow-request
- name: DescribeAccessRequest
  property_count: 2
  slug: amazon-transfer-family-describe-access-request
- name: DescribeAccessResponse
  property_count: 2
  slug: amazon-transfer-family-describe-access-response
- name: DescribeAgreementRequest
  property_count: 2
  slug: amazon-transfer-family-describe-agreement-request
- name: DescribeAgreementResponse
  property_count: 1
  slug: amazon-transfer-family-describe-agreement-response
- name: DescribeCertificateRequest
  property_count: 1
  slug: amazon-transfer-family-describe-certificate-request
- name: DescribeCertificateResponse
  property_count: 1
  slug: amazon-transfer-family-describe-certificate-response
- name: DescribeConnectorRequest
  property_count: 1
  slug: amazon-transfer-family-describe-connector-request
- name: DescribeConnectorResponse
  property_count: 1
  slug: amazon-transfer-family-describe-connector-response
- name: DescribeExecutionRequest
  property_count: 2
  slug: amazon-transfer-family-describe-execution-request
- name: DescribeExecutionResponse
  property_count: 2
  slug: amazon-transfer-family-describe-execution-response
- name: DescribeHostKeyRequest
  property_count: 2
  slug: amazon-transfer-family-describe-host-key-request
- name: DescribeHostKeyResponse
  property_count: 1
  slug: amazon-transfer-family-describe-host-key-response
- name: DescribeProfileRequest
  property_count: 1
  slug: amazon-transfer-family-describe-profile-request
- name: DescribeProfileResponse
  property_count: 1
  slug: amazon-transfer-family-describe-profile-response
- name: DescribeSecurityPolicyRequest
  property_count: 1
  slug: amazon-transfer-family-describe-security-policy-request
- name: DescribeSecurityPolicyResponse
  property_count: 1
  slug: amazon-transfer-family-describe-security-policy-response
- name: DescribeServerRequest
  property_count: 1
  slug: amazon-transfer-family-describe-server-request
- name: DescribeServerResponse
  property_count: 1
  slug: amazon-transfer-family-describe-server-response
- name: DescribeUserRequest
  property_count: 2
  slug: amazon-transfer-family-describe-user-request
- name: DescribeUserResponse
  property_count: 2
  slug: amazon-transfer-family-describe-user-response
- name: DescribeWebAppCustomizationRequest
  property_count: 1
  slug: amazon-transfer-family-describe-web-app-customization-request
- name: DescribeWebAppCustomizationResponse
  property_count: 1
  slug: amazon-transfer-family-describe-web-app-customization-response
- name: DescribeWebAppRequest
  property_count: 1
  slug: amazon-transfer-family-describe-web-app-request
- name: DescribeWebAppResponse
  property_count: 1
  slug: amazon-transfer-family-describe-web-app-response
- name: DescribeWorkflowRequest
  property_count: 1
  slug: amazon-transfer-family-describe-workflow-request
- name: DescribeWorkflowResponse
  property_count: 1
  slug: amazon-transfer-family-describe-workflow-response
- name: ImportCertificateRequest
  property_count: 8
  slug: amazon-transfer-family-import-certificate-request
- name: ImportCertificateResponse
  property_count: 1
  slug: amazon-transfer-family-import-certificate-response
- name: ImportHostKeyRequest
  property_count: 6
  slug: amazon-transfer-family-import-host-key-request
- name: ImportHostKeyResponse
  property_count: 2
  slug: amazon-transfer-family-import-host-key-response
- name: ImportSshPublicKeyRequest
  property_count: 3
  slug: amazon-transfer-family-import-ssh-public-key-request
- name: ImportSshPublicKeyResponse
  property_count: 3
  slug: amazon-transfer-family-import-ssh-public-key-response
- name: ListAccessesRequest
  property_count: 3
  slug: amazon-transfer-family-list-accesses-request
- name: ListAccessesResponse
  property_count: 3
  slug: amazon-transfer-family-list-accesses-response
- name: ListAgreementsRequest
  property_count: 3
  slug: amazon-transfer-family-list-agreements-request
- name: ListAgreementsResponse
  property_count: 2
  slug: amazon-transfer-family-list-agreements-response
- name: ListCertificatesRequest
  property_count: 2
  slug: amazon-transfer-family-list-certificates-request
- name: ListCertificatesResponse
  property_count: 2
  slug: amazon-transfer-family-list-certificates-response
- name: ListConnectorsRequest
  property_count: 2
  slug: amazon-transfer-family-list-connectors-request
- name: ListConnectorsResponse
  property_count: 2
  slug: amazon-transfer-family-list-connectors-response
- name: ListExecutionsRequest
  property_count: 3
  slug: amazon-transfer-family-list-executions-request
- name: ListExecutionsResponse
  property_count: 3
  slug: amazon-transfer-family-list-executions-response
- name: ListFileTransferResultsRequest
  property_count: 4
  slug: amazon-transfer-family-list-file-transfer-results-request
- name: ListFileTransferResultsResponse
  property_count: 2
  slug: amazon-transfer-family-list-file-transfer-results-response
- name: ListHostKeysRequest
  property_count: 3
  slug: amazon-transfer-family-list-host-keys-request
- name: ListHostKeysResponse
  property_count: 3
  slug: amazon-transfer-family-list-host-keys-response
- name: ListProfilesRequest
  property_count: 3
  slug: amazon-transfer-family-list-profiles-request
- name: ListProfilesResponse
  property_count: 2
  slug: amazon-transfer-family-list-profiles-response
- name: ListSecurityPoliciesRequest
  property_count: 2
  slug: amazon-transfer-family-list-security-policies-request
- name: ListSecurityPoliciesResponse
  property_count: 2
  slug: amazon-transfer-family-list-security-policies-response
- name: ListServersRequest
  property_count: 2
  slug: amazon-transfer-family-list-servers-request
- name: ListServersResponse
  property_count: 2
  slug: amazon-transfer-family-list-servers-response
- name: ListTagsForResourceRequest
  property_count: 3
  slug: amazon-transfer-family-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 3
  slug: amazon-transfer-family-list-tags-for-resource-response
- name: ListUsersRequest
  property_count: 3
  slug: amazon-transfer-family-list-users-request
- name: ListUsersResponse
  property_count: 3
  slug: amazon-transfer-family-list-users-response
- name: ListWebAppsRequest
  property_count: 2
  slug: amazon-transfer-family-list-web-apps-request
- name: ListWebAppsResponse
  property_count: 2
  slug: amazon-transfer-family-list-web-apps-response
- name: ListWorkflowsRequest
  property_count: 2
  slug: amazon-transfer-family-list-workflows-request
- name: ListWorkflowsResponse
  property_count: 2
  slug: amazon-transfer-family-list-workflows-response
- name: SendWorkflowStepStateRequest
  property_count: 4
  slug: amazon-transfer-family-send-workflow-step-state-request
- name: SendWorkflowStepStateResponse
  property_count: 0
  slug: amazon-transfer-family-send-workflow-step-state-response
- name: StartDirectoryListingRequest
  property_count: 4
  slug: amazon-transfer-family-start-directory-listing-request
- name: StartDirectoryListingResponse
  property_count: 2
  slug: amazon-transfer-family-start-directory-listing-response
- name: StartFileTransferRequest
  property_count: 6
  slug: amazon-transfer-family-start-file-transfer-request
- name: StartFileTransferResponse
  property_count: 1
  slug: amazon-transfer-family-start-file-transfer-response
- name: StartRemoteDeleteRequest
  property_count: 2
  slug: amazon-transfer-family-start-remote-delete-request
- name: StartRemoteDeleteResponse
  property_count: 1
  slug: amazon-transfer-family-start-remote-delete-response
- name: StartRemoteMoveRequest
  property_count: 3
  slug: amazon-transfer-family-start-remote-move-request
- name: StartRemoteMoveResponse
  property_count: 1
  slug: amazon-transfer-family-start-remote-move-response
- name: StartServerRequest
  property_count: 1
  slug: amazon-transfer-family-start-server-request
- name: StopServerRequest
  property_count: 1
  slug: amazon-transfer-family-stop-server-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-transfer-family-tag-resource-request
- name: TestConnectionRequest
  property_count: 1
  slug: amazon-transfer-family-test-connection-request
- name: TestConnectionResponse
  property_count: 4
  slug: amazon-transfer-family-test-connection-response
- name: TestIdentityProviderRequest
  property_count: 5
  slug: amazon-transfer-family-test-identity-provider-request
- name: TestIdentityProviderResponse
  property_count: 4
  slug: amazon-transfer-family-test-identity-provider-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-transfer-family-untag-resource-request
- name: UpdateAccessRequest
  property_count: 8
  slug: amazon-transfer-family-update-access-request
- name: UpdateAccessResponse
  property_count: 2
  slug: amazon-transfer-family-update-access-response
- name: UpdateAgreementRequest
  property_count: 11
  slug: amazon-transfer-family-update-agreement-request
- name: UpdateAgreementResponse
  property_count: 1
  slug: amazon-transfer-family-update-agreement-response
- name: UpdateCertificateRequest
  property_count: 4
  slug: amazon-transfer-family-update-certificate-request
- name: UpdateCertificateResponse
  property_count: 1
  slug: amazon-transfer-family-update-certificate-response
- name: UpdateConnectorRequest
  property_count: 9
  slug: amazon-transfer-family-update-connector-request
- name: UpdateConnectorResponse
  property_count: 1
  slug: amazon-transfer-family-update-connector-response
- name: UpdateHostKeyRequest
  property_count: 5
  slug: amazon-transfer-family-update-host-key-request
- name: UpdateHostKeyResponse
  property_count: 2
  slug: amazon-transfer-family-update-host-key-response
- name: UpdateProfileRequest
  property_count: 2
  slug: amazon-transfer-family-update-profile-request
- name: UpdateProfileResponse
  property_count: 1
  slug: amazon-transfer-family-update-profile-response
- name: UpdateServerRequest
  property_count: 17
  slug: amazon-transfer-family-update-server-request
- name: UpdateServerResponse
  property_count: 1
  slug: amazon-transfer-family-update-server-response
- name: UpdateUserRequest
  property_count: 8
  slug: amazon-transfer-family-update-user-request
- name: UpdateUserResponse
  property_count: 2
  slug: amazon-transfer-family-update-user-response
- name: UpdateWebAppCustomizationRequest
  property_count: 4
  slug: amazon-transfer-family-update-web-app-customization-request
- name: UpdateWebAppCustomizationResponse
  property_count: 1
  slug: amazon-transfer-family-update-web-app-customization-response
- name: UpdateWebAppRequest
  property_count: 5
  slug: amazon-transfer-family-update-web-app-request
- name: UpdateWebAppResponse
  property_count: 1
  slug: amazon-transfer-family-update-web-app-response
jsonld:
- class_count: 0
  name: Amazon Transfer Family Context
  property_count: 0
  slug: amazon-transfer-family-context
layout: provider
modified: '2026-11-11'
name: Amazon Transfer Family
nav: Providers
network: true
overview: 'Amazon Transfer Family is listed with 71 APIs on the [APIs.io](https://apis.io/) network, including CreateAccess API, CreateAgreement API, CreateConnector API, and 68 more. Tagged areas include Amazon Web Services, File Transfer, FTP, SFTP, and FTPS.


  The Amazon Transfer Family catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Amazon Transfer Family''s developer surface includes CLI, changelog, authentication, pricing, developer portal, documentation, developer console, and 41 more developer resources.'
plans:
- name: Amazon Transfer Family Plans Pricing
  plan_count: 9
  slug: amazon-transfer-family-plans-pricing
- name: Amazon Transfer Family Price Estimates
  plan_count: 0
  slug: amazon-transfer-family-price-estimates
random_paper: 7
rate_limits:
- limit_count: 9
  name: Amazon Transfer Family Rate Limits
  slug: amazon-transfer-family-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Amazon Transfer Family API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: amazon-transfer-family-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Amazon Transfer Family API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 8
  slug: amazon-transfer-family-spectral-rules
score:
  band: exemplar
  composite: 81.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 76.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 81.64
  coverage:
    artifact_dirs: 45
    catalog_earned: 90.0
    catalog_earned_first_party: 24.0
    catalog_gap: 25.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 76.8
    developer_ergonomics: 76.7
    discoverability: 91.1
    operational_transparency: 71.4
  previous_composite: 81.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 71
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/amazon-transfer-family/amazon-transfer-family-2026-06-20T171837.png
security:
- kind: authentication
  name: Amazon Transfer Family Authentication
  slug: amazon-transfer-family-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Transfer Family Domain Security
  slug: amazon-transfer-family-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Transfer Family Vulnerability Disclosure
  slug: amazon-transfer-family-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Transfer Family Trust Center
  slug: amazon-transfer-family-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-transfer-family
tags:
- Amazon Web Services
- File Transfer
- FTP
- SFTP
- FTPS
- AS2
- Managed File Transfer
use_cases:
- description: Use Amazon Transfer Family to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/aws-transfer-family/
---
